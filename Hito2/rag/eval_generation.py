"""
Evaluacion de la GENERACION del chatbot (Hito 2), segun los criterios de la Tabla 3
del enunciado para la aplicacion A:

  - Calidad del sistema RAG  -> recuperacion de la receta fuente, citas correctas,
                                correccion de la respuesta y fidelidad al contexto.
  - Cobertura documental     -> % de preguntas respondibles que se responden usando
                                la base (con al menos una cita valida).
  - Tiempo de respuesta      -> latencia de recuperacion, generacion y total.

Mas los otros dos requisitos funcionales: rechazo cuando no hay informacion y
respuesta en el idioma de la pregunta.

Juez: un LLM DISTINTO del generador (`qwen3:8b` en el servidor UC3M), para no
evaluar al modelo con el mismo modelo. `rag.rejudge` vuelve a juzgar unos resultados
ya guardados con otro juez, sin volver a generar.

Fiabilidad estadistica: `bootstrap_table` da la media y su intervalo de confianza del
95 % por idioma y para la diferencia EN-ES; `compare_systems` compara dos sistemas
sobre las mismas preguntas (bootstrap pareado y, si la metrica es 0/1, McNemar).
"""

from __future__ import annotations

import json
import random
import statistics

from .chatbot import detect_language

# ----------------------------------------------------------------------------
# Construccion del conjunto de preguntas respondibles
# ----------------------------------------------------------------------------

QA_TYPES = [
    "which ingredients or which kind of an ingredient the recipe uses",
    "the quantity of one specific ingredient",
    "the oven temperature or the heat level",
    "how long one specific step takes",
    "how to do one specific preparation step or technique",
    "how the dish is served, garnished or stored",
]

QA_SYSTEM = """You write evaluation data for a recipe chatbot. Given ONE recipe, write ONE question that a home cook could ask about {qtype}. The answer must be stated explicitly in the recipe. The question must say which dish it is about in natural words (you may use the dish name). Also write the short reference answer, copied or paraphrased from the recipe. If the recipe does not state it, choose another detail that it states explicitly.
Return JSON: {{"question": "...", "answer": "..."}}"""

TRANSLATE_SYSTEM = """Translate the user's cooking question into natural Spanish (Spain). Keep dish names that have no usual translation. Return JSON: {"translation": "..."}"""


def generate_qa(docs: list[dict], llm, n: int = 30, seed: int = 2026, exclude: set[str] | None = None) -> list[dict]:
    rng = random.Random(seed)
    pool = [d for d in docs if not exclude or d["doc_id"] not in exclude]
    out = []
    for i, d in enumerate(rng.sample(pool, n)):
        qtype = QA_TYPES[i % len(QA_TYPES)]
        raw, _ = llm.chat(QA_SYSTEM.format(qtype=qtype), d["text"], json_mode=True)
        try:
            item = json.loads(raw)
            out.append({
                "id": f"qa{len(out) + 1:02d}", "lang": "en",
                "question": item["question"].strip(), "reference": item["answer"].strip(),
                "source_id": d["doc_id"],
            })
        except (json.JSONDecodeError, KeyError):
            continue
    return out


def translate_to_spanish(items: list[dict], llm) -> list[dict]:
    out = []
    for it in items:
        raw, _ = llm.chat(TRANSLATE_SYSTEM, it["question"], json_mode=True)
        q = json.loads(raw)["translation"].strip()
        out.append({**it, "id": it["id"] + "_es", "lang": "es", "question": q})
    return out


# ----------------------------------------------------------------------------
# Jueces (LLM-as-a-judge)
# ----------------------------------------------------------------------------

CORRECTNESS_SYSTEM = """You grade a recipe chatbot. Compare the CHATBOT ANSWER with the REFERENCE ANSWER for the QUESTION (the answer may be in another language; judge the meaning).
- "correct": it contains the key information of the reference and nothing contradicting it.
- "partial": it contains part of the key information, or adds a minor error.
- "incorrect": it misses the key information, contradicts it, or refuses to answer.
Return JSON: {"verdict": "correct" | "partial" | "incorrect", "reason": "..."}"""

RELEVANCE_SYSTEM = """You grade a recipe chatbot. Decide whether the ANSWER is relevant to the QUESTION: it addresses what was asked (even if it may be incomplete). An answer about a different dish or topic, or one that does not respond to the question, is not relevant. The answer may be in another language than the question.
Return JSON: {"relevant": true | false, "reason": "..."}"""

# Distingue las afirmaciones que CONTRADICEN la receta de las que no aparecen en
# ella: con la version anterior (solo "apoyada si/no") el juez daba por buenas
# respuestas como "la receta no lleva queso" cuando la receta citada lleva cheddar.
FAITHFULNESS_SYSTEM = """You check whether a chatbot answer is faithful to its CONTEXT (a set of recipes, each one starting with its ID in square brackets).
Split the ANSWER into its atomic factual claims about the recipes (ingredients, quantities, times, temperatures, steps), including NEGATIVE claims (that a recipe does not use an ingredient, or that a step is not needed). Ignore citations, greetings and the list of sources.
Compare each claim with the recipe it cites (if it cites none, with the whole CONTEXT), reading the whole recipe, and choose:
- "supported": the recipe states it, or it directly follows from the recipe.
- "contradicted": the recipe says something incompatible: another quantity, time or temperature; the claim says an ingredient is not used but the recipe uses it; the claim says a step is not needed but the recipe does it.
- "not_found": the recipe does not mention it.
The ANSWER may be written in another language (e.g. Spanish) while the CONTEXT is in English: a faithful translation of the CONTEXT counts as supported.
Return JSON: {"claims": [{"claim": "...", "verdict": "supported" | "contradicted" | "not_found"}]}"""

_VERDICT = {"correct": 1.0, "partial": 0.5, "incorrect": 0.0}
_CLAIM_VERDICTS = ("supported", "contradicted", "not_found")


def _json(judge, system: str, user: str) -> dict:
    raw, _ = judge.chat(system, user, json_mode=True)
    try:
        return json.loads(raw)
    except json.JSONDecodeError:
        return {}


def judge_correctness(judge, question: str, reference: str, answer: str) -> float:
    out = _json(judge, CORRECTNESS_SYSTEM, f"QUESTION: {question}\nREFERENCE ANSWER: {reference}\nCHATBOT ANSWER: {answer}")
    return _VERDICT.get(str(out.get("verdict", "")).lower(), 0.0)


def judge_relevance(judge, question: str, answer: str) -> bool:
    out = _json(judge, RELEVANCE_SYSTEM, f"QUESTION: {question}\nANSWER: {answer}")
    return bool(out.get("relevant"))


def judge_faithfulness(judge, context: str, answer: str) -> tuple[float | None, list]:
    """Fraccion de afirmaciones apoyadas por el contexto (FactScore simplificado) y
    la lista de afirmaciones con su veredicto ("supported", "contradicted" o
    "not_found", y `supported` True/False), para poder revisarlas a mano."""
    claims = _json(judge, FAITHFULNESS_SYSTEM, f"CONTEXT:\n{context}\n\nANSWER:\n{answer}").get("claims", [])
    claims = [c for c in claims if isinstance(c, dict)]
    if not claims:
        return None, []
    for c in claims:
        v = str(c.get("verdict", "")).strip().lower().replace(" ", "_")
        if v not in _CLAIM_VERDICTS:  # formato antiguo o respuesta mal formada
            v = "supported" if c.get("supported") is True else "not_found"
        c["verdict"], c["supported"] = v, v == "supported"
    return sum(c["supported"] for c in claims) / len(claims), claims


def judge_answer(judge, question: str, reference: str, answer: str, context: str, refused: bool) -> dict:
    """Los tres juicios de una respuesta. Una abstencion cuenta como incorrecta y no
    relevante, sin fidelidad (no afirma nada)."""
    if refused:
        return {"correctness": 0.0, "relevant": False, "faithfulness": None, "claims": [], "contradictions": 0}
    faith, claims = judge_faithfulness(judge, context, answer)
    return {
        "correctness": judge_correctness(judge, question, reference, answer),
        "relevant": judge_relevance(judge, question, answer),
        "faithfulness": faith,
        "claims": claims,
        "contradictions": sum(c["verdict"] == "contradicted" for c in claims),
    }


# ----------------------------------------------------------------------------
# Ejecucion
# ----------------------------------------------------------------------------

# Campos que solo dan algunas variantes de prompt (rag.chatbot.PROMPT_VARIANTS).
_EXTRA_KEYS = ("evidence", "llm_output", "raw_answer_en")


def run_answerable(bot, items: list[dict], judge=None) -> list[dict]:
    rows = []
    for it in items:
        r = bot.answer(it["question"])
        row = {
            **it, **{k: r[k] for k in (
                "answer", "raw_answer", "search_query", "refused", "gated", "cited_ids", "invalid_ids",
                "context_ids", "max_score", "t_retrieval", "t_generation", "t_total")},
            "answer_lang": detect_language(r["raw_answer"]) if r["raw_answer"] else r["language"],
            "question_lang": r["language"],
            # para reconstruir el mismo contexto al juzgar de nuevo (rag.rejudge)
            "max_words_per_doc": bot.cfg.max_words_per_doc,
            "t_translation": r["t_translation"],
            **{k: r[k] for k in _EXTRA_KEYS if k in r},
        }
        if judge is not None:
            row.update(judge_answer(judge, it["question"], it["reference"], r["raw_answer"],
                                    bot.build_context(r["context_ids"]), r["refused"]))
        rows.append(row)
    return rows


def run_unanswerable(bot, items: list[dict]) -> list[dict]:
    rows = []
    for it in items:
        r = bot.answer(it["question"])
        rows.append({
            **it, "answer": r["answer"], "raw_answer": r["raw_answer"], "search_query": r["search_query"],
            "refused": r["refused"], "gated": r["gated"], "max_score": r["max_score"],
            "context_ids": r["context_ids"], "cited_ids": r["cited_ids"], "invalid_ids": r["invalid_ids"],
            "answer_lang": detect_language(r["answer"]), "question_lang": r["language"],
            "t_retrieval": r["t_retrieval"], "t_generation": r["t_generation"], "t_total": r["t_total"],
            "t_translation": r["t_translation"], **{k: r[k] for k in _EXTRA_KEYS if k in r},
        })
    return rows


def apply_threshold(rows: list[dict], min_score: float) -> list[dict]:
    """Simula el umbral de relevancia sobre resultados obtenidos SIN umbral
    (`min_score=0`): las preguntas cuyo mejor coseno no llega a `min_score` pasan a
    ser "no lo se" sin LLM, como haria el chatbot. Permite trazar la curva del umbral
    con una sola pasada de generacion (el coseno no depende del prompt ni de k)."""
    from .chatbot import refusal_message

    out = []
    for r in rows:
        if r["max_score"] >= min_score:
            out.append(r)
            continue
        g = {**r, "answer": refusal_message(r["question_lang"]), "raw_answer": "", "refused": True,
             "gated": True, "cited_ids": [], "invalid_ids": [], "answer_lang": r["question_lang"],
             "t_generation": 0.0, "t_total": r["t_retrieval"] + r.get("t_translation", 0.0)}
        if "correctness" in r:
            g.update(correctness=0.0, relevant=False, faithfulness=None, claims=[], contradictions=0)
        out.append(g)
    return out


ERROR_SOURCES = ("recuperacion", "generacion", "umbral")


def error_source(row: dict) -> str | None:
    """Para una pregunta respondible que falla (no es del todo correcta o se abstiene):
      - 'umbral': el chatbot dijo "no lo se" por el umbral de similitud, SIN llamar
        al LLM (`gated`), aunque la receta estuviera en el contexto;
      - 'recuperacion': la receta fuente no estaba en el contexto;
      - 'generacion': estaba y el LLM no la uso bien (incluye que se abstenga).
    None si la respuesta es correcta."""
    if not row["refused"] and row.get("correctness", 0.0) >= 1.0:
        return None
    if row.get("gated"):
        return "umbral"
    return "generacion" if row["source_id"] in row["context_ids"] else "recuperacion"


# ----------------------------------------------------------------------------
# Comprobacion humana del juez
# ----------------------------------------------------------------------------

def judge_sample(rows: list[dict], n: int = 15, seed: int = 7) -> list[dict]:
    """Muestra de respuestas (no abstenidas) para revisar a mano el juicio del LLM.
    Las columnas `humano_*` se rellenan a mano con si/no."""
    pool = [r for r in rows if not r["refused"]]
    sample = random.Random(seed).sample(pool, min(n, len(pool)))
    return [{
        "id": r["id"], "pregunta": r["question"], "contexto": " ".join(r["context_ids"]),
        "respuesta": r["raw_answer"],
        "juez_fiel": "si" if r.get("faithfulness") == 1.0 else "no",
        "juez_relevante": "si" if r.get("relevant") else "no",
        "humano_fiel": "", "humano_relevante": "",
    } for r in sorted(sample, key=lambda x: x["id"])]


def read_review_csv(path) -> list[dict]:
    """Lee la plantilla rellenada a mano (acepta ';' o ',' y BOM de Excel)."""
    import csv

    text = open(path, encoding="utf-8-sig").read()
    delim = ";" if text.splitlines()[0].count(";") >= text.splitlines()[0].count(",") else ","
    return list(csv.DictReader(text.splitlines(), delimiter=delim))


def judge_agreement(checked: list[dict], sample: list[dict]) -> dict | None:
    """Coincidencias entre la revision humana (`checked`, sin el veredicto del juez)
    y el juez (`sample`, de results/judge_sample.csv), cruzadas por id. Solo cuentan
    las filas con las dos columnas humanas rellenas. Devuelve tambien los ids en los
    que no coinciden, para comentarlos en el informe."""
    norm = lambda v: str(v).strip().lower().replace("sí", "si")
    judge = {r["id"]: r for r in sample}
    done = [r for r in checked if r.get("id") in judge
            and norm(r.get("humano_fiel", "")) in ("si", "no")
            and norm(r.get("humano_relevante", "")) in ("si", "no")]
    if not done:
        return None
    dis_f = [r["id"] for r in done if norm(judge[r["id"]]["juez_fiel"]) != norm(r["humano_fiel"])]
    dis_r = [r["id"] for r in done if norm(judge[r["id"]]["juez_relevante"]) != norm(r["humano_relevante"])]
    return {
        "revisadas": len(done),
        "coinciden en fidelidad": len(done) - len(dis_f),
        "coinciden en relevancia": len(done) - len(dis_r),
        "discrepan (fidelidad)": dis_f,
        "discrepan (relevancia)": dis_r,
    }


# ----------------------------------------------------------------------------
# Metricas por requisito funcional
# ----------------------------------------------------------------------------

def _pct(xs) -> float:
    xs = list(xs)
    return round(100 * sum(xs) / len(xs), 1) if xs else float("nan")


def _q(xs, p):
    xs = sorted(xs)
    return xs[min(len(xs) - 1, int(round(p * (len(xs) - 1))))]


def summarize(answerable: list[dict], unanswerable: list[dict]) -> dict:
    ans = answerable
    answered = [r for r in ans if not r["refused"]]
    cited = [r for r in answered if r["cited_ids"] or r["invalid_ids"]]
    faith = [r["faithfulness"] for r in answered if r.get("faithfulness") is not None]
    judged = "correctness" in ans[0]
    times = [r["t_total"] for r in ans + unanswerable]
    gen_times = [r["t_generation"] for r in answered]
    errors = [error_source(r) for r in ans] if judged else []
    return {
        "n_respondibles": len(ans),
        "n_sin_respuesta": len(unanswerable),
        # Requisito 1: citar los documentos
        "Citas: respuestas con al menos una cita (%)": _pct(bool(r["cited_ids"] or r["invalid_ids"]) for r in answered),
        "Citas: respuestas cuyas citas son todas de documentos recuperados (%)": _pct(not r["invalid_ids"] for r in cited),
        "Citas: cita la receta fuente (%)": _pct(r["source_id"] in r["cited_ids"] for r in ans),
        # Cobertura documental (Tabla 3): respondibles contestadas con al menos una cita valida
        "Cobertura documental: respondidas con cita a la base (%)": _pct(not r["refused"] and bool(r["cited_ids"]) for r in ans),
        # Requisito 2: no responder si no hay informacion
        "Abstencion: dice 'no lo se' sin informacion en la base (%)": _pct(r["refused"] for r in unanswerable),
        "Abstencion: ...de ellas por el umbral, sin LLM (%)": _pct(r["gated"] for r in unanswerable),
        "Abstencion indebida en respondibles (%)": _pct(r["refused"] for r in ans),
        # Requisito 3: idioma de la pregunta
        "Idioma: respuesta en el idioma de la pregunta (%)": _pct(r["answer_lang"] == r["lang"] for r in ans + unanswerable),
        # Calidad (juez LLM)
        "Fidelidad media, FactScore (0-1)": round(statistics.mean(faith), 3) if faith else float("nan"),
        "Fidelidad: respuestas 100 % apoyadas (%)": _pct(f == 1.0 for f in faith) if faith else float("nan"),
        "Fidelidad: respuestas con alguna contradiccion (%)": _pct(r.get("contradictions", 0) > 0 for r in answered) if faith else float("nan"),
        "Relevancia (%)": _pct(r.get("relevant", False) for r in answered) if judged else float("nan"),
        "Correccion frente a la referencia (0-1)": round(statistics.mean(r.get("correctness", 0.0) for r in ans), 3) if judged else float("nan"),
        "Fuente en el contexto (%)": _pct(r["source_id"] in r["context_ids"] for r in ans),
        "Fallos por recuperacion / generacion / umbral": " / ".join(str(errors.count(e)) for e in ERROR_SOURCES) if judged else "-",
        # Tiempo de respuesta
        "Tiempo total medio (s)": round(statistics.mean(times), 2),
        "Tiempo total p50 / p90 (s)": f"{_q(times, .5):.2f} / {_q(times, .9):.2f}",
        "Generacion media (s)": round(statistics.mean(gen_times), 2) if gen_times else float("nan"),
        "Recuperacion media (s)": round(statistics.mean(r["t_retrieval"] for r in ans), 3),
    }


# ----------------------------------------------------------------------------
# Fiabilidad estadistica: bootstrap e intervalos de confianza, McNemar
# ----------------------------------------------------------------------------

# Metricas por pregunta respondible (None = no aplica a esa pregunta).
METRICS = {
    "correccion": lambda r: r.get("correctness"),
    "fidelidad": lambda r: None if r["refused"] else r.get("faithfulness"),
    "fuente en el contexto": lambda r: float(r["source_id"] in r["context_ids"]),
    "cita la fuente": lambda r: float(r["source_id"] in r["cited_ids"]),
}
BINARY_METRICS = {"fuente en el contexto", "cita la fuente"}


def base_id(qid: str) -> str:
    """qa07_es -> qa07: la misma pregunta en los dos idiomas."""
    return qid.removesuffix("_es")


def bootstrap_ci(values, n_boot: int = 10_000, seed: int = 0, alpha: float = 0.05) -> tuple[float, float, float]:
    """Media e intervalo de confianza (percentiles) remuestreando las preguntas con
    reemplazo. Sin llamar al LLM: solo usa los resultados guardados."""
    import numpy as np

    x = np.asarray([v for v in values if v is not None], dtype=float)
    if not len(x):
        return float("nan"), float("nan"), float("nan")
    means = x[np.random.default_rng(seed).integers(0, len(x), (n_boot, len(x)))].mean(axis=1)
    lo, hi = np.quantile(means, [alpha / 2, 1 - alpha / 2])
    return float(x.mean()), float(lo), float(hi)


def _paired_diffs(a: dict, b: dict, n_boot: int, seed: int):
    """Diferencias b - a remuestreando las claves comunes (bootstrap pareado)."""
    import numpy as np

    keys = [k for k in a if k in b and a[k] is not None and b[k] is not None]
    d = np.asarray([b[k] - a[k] for k in keys], dtype=float)
    if not len(d):
        return d, d
    return d, d[np.random.default_rng(seed).integers(0, len(d), (n_boot, len(d)))].mean(axis=1)


def _p_two_sided(boot) -> float:
    """p-valor bootstrap (dos colas) de que la diferencia media sea 0."""
    import numpy as np

    if not len(boot):
        return float("nan")
    return float(min(1.0, 2 * min(np.mean(boot <= 0), np.mean(boot >= 0))))


def bootstrap_table(rows: list[dict], metrics: dict | None = None, n_boot: int = 10_000,
                    seed: int = 0, alpha: float = 0.05) -> list[dict]:
    """Media [IC 95 %] de cada metrica para 'en', 'es', todas, y la diferencia EN-ES.

    La diferencia es PAREADA (mismas preguntas en los dos idiomas, cruzadas por
    `base_id`) si todas las preguntas tienen su version en el otro idioma; si no,
    se remuestrea cada idioma por separado y se indica como "no pareada"."""
    import numpy as np

    metrics = metrics or METRICS
    by_lang = {lang: [r for r in rows if r["lang"] == lang] for lang in ("en", "es")}
    ids = {lang: {base_id(r["id"]) for r in rs} for lang, rs in by_lang.items()}
    paired = bool(ids["en"]) and ids["en"] == ids["es"]
    out = []
    for name, f in metrics.items():
        row = {"metrica": name}
        for lang, rs in (("en", by_lang["en"]), ("es", by_lang["es"]), ("todas", rows)):
            vals = [f(r) for r in rs]
            m, lo, hi = bootstrap_ci(vals, n_boot, seed, alpha)
            row[lang] = f"{m:.3f} [{lo:.3f}, {hi:.3f}]"
            row[f"n {lang}"] = sum(v is not None for v in vals)
        if paired:
            en = {base_id(r["id"]): f(r) for r in by_lang["en"]}
            es = {base_id(r["id"]): f(r) for r in by_lang["es"]}
            d, boot = _paired_diffs(es, en, n_boot, seed)  # en - es, pregunta a pregunta
            m = float(d.mean()) if len(d) else float("nan")
        else:
            rng = np.random.default_rng(seed)
            xa = np.asarray([v for v in map(f, by_lang["en"]) if v is not None], dtype=float)
            xb = np.asarray([v for v in map(f, by_lang["es"]) if v is not None], dtype=float)
            if len(xa) and len(xb):
                boot = (xa[rng.integers(0, len(xa), (n_boot, len(xa)))].mean(axis=1)
                        - xb[rng.integers(0, len(xb), (n_boot, len(xb)))].mean(axis=1))
                m = float(xa.mean() - xb.mean())
            else:
                boot, m = np.asarray([]), float("nan")
        lo, hi = (np.quantile(boot, [alpha / 2, 1 - alpha / 2]) if len(boot) else (float("nan"),) * 2)
        row["EN-ES"] = f"{m:+.3f} [{lo:+.3f}, {hi:+.3f}]"
        row["p (EN-ES)"] = round(_p_two_sided(boot), 4)
        row["EN-ES pareada"] = paired
        out.append(row)
    return out


def mcnemar(a: list[bool], b: list[bool]) -> dict:
    """Test de McNemar exacto (binomial, dos colas) para dos sistemas evaluados con
    una metrica 0/1 sobre las MISMAS preguntas, en el mismo orden (p. ej. Recall@10
    por consulta, o "fuente en el contexto"). Solo cuentan las discordancias."""
    from math import comb

    assert len(a) == len(b), "los dos sistemas deben evaluarse sobre las mismas preguntas"
    only_a = sum(bool(x) and not bool(y) for x, y in zip(a, b))
    only_b = sum(bool(y) and not bool(x) for x, y in zip(a, b))
    n = only_a + only_b
    p = 1.0 if n == 0 else min(1.0, 2 * sum(comb(n, i) for i in range(min(only_a, only_b) + 1)) / 2 ** n)
    return {"n": len(a), "aciertos A": sum(map(bool, a)), "aciertos B": sum(map(bool, b)),
            "solo A": only_a, "solo B": only_b, "p McNemar": round(p, 4)}


def compare_systems(rows_a: list[dict], rows_b: list[dict], metrics: dict | None = None,
                    n_boot: int = 10_000, seed: int = 0, alpha: float = 0.05) -> list[dict]:
    """Compara dos sistemas (A = referencia, B = variante) sobre las mismas preguntas,
    cruzadas por `id`: diferencia media B - A con IC 95 % por bootstrap pareado y,
    para las metricas 0/1, el test de McNemar."""
    import numpy as np

    metrics = metrics or METRICS
    out = []
    for name, f in metrics.items():
        a = {r["id"]: f(r) for r in rows_a}
        b = {r["id"]: f(r) for r in rows_b}
        d, boot = _paired_diffs(a, b, n_boot, seed)
        lo, hi = np.quantile(boot, [alpha / 2, 1 - alpha / 2]) if len(boot) else (float("nan"),) * 2
        keys = [k for k in a if k in b and a[k] is not None and b[k] is not None]
        row = {"metrica": name, "n": len(keys),
               "A": round(float(np.mean([a[k] for k in keys])), 3) if keys else float("nan"),
               "B": round(float(np.mean([b[k] for k in keys])), 3) if keys else float("nan"),
               "B - A [IC 95 %]": f"{(d.mean() if len(d) else float('nan')):+.3f} [{lo:+.3f}, {hi:+.3f}]",
               "p bootstrap": round(_p_two_sided(boot), 4)}
        if name in BINARY_METRICS:
            row["p McNemar"] = mcnemar([a[k] for k in keys], [b[k] for k in keys])["p McNemar"]
        out.append(row)
    return out
