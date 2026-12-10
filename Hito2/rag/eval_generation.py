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

Juez: `qwen3:8b` en el servidor UC3M, de otra familia que el generador (`llama3.1:8b`).
Como `qwen3:8b` tambien escribio las preguntas y las referencias, `rejudge` vuelve a
juzgar las respuestas guardadas con un segundo juez, sin regenerarlas.
"""

from __future__ import annotations

import json
import random
import statistics

from .chatbot import build_context, detect_language, REFUSALS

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

FAITHFULNESS_SYSTEM = """You check whether a chatbot answer is supported by its CONTEXT (a set of recipes).
Split the ANSWER into its atomic factual claims about the recipes (ingredients, quantities, times, temperatures, steps). Ignore citations, greetings and the list of sources. For each claim decide if it is stated in, or directly follows from, the CONTEXT. The ANSWER may be written in another language (e.g. Spanish) while the CONTEXT is in English: a faithful translation of the CONTEXT counts as supported.
Return JSON: {"claims": [{"claim": "...", "supported": true | false}]}"""

# Variante que distingue las afirmaciones que contradicen el contexto (p. ej. qa01:
# "no lleva queso" cuando la receta lleva cheddar).
FAITHFULNESS_STRICT_SYSTEM = """You check whether a chatbot answer is supported by its CONTEXT (a set of recipes).
Split the ANSWER into its atomic factual claims about the recipes (ingredients, quantities, times, temperatures, steps), including yes/no conclusions such as "the recipe does not include cheese". Ignore citations, greetings and the list of sources. For each claim decide:
- "supported": it is stated in, or directly follows from, the CONTEXT;
- "contradicted": the CONTEXT says the opposite (e.g. the answer says an ingredient or step is not in the recipe and the recipe has it, or a different quantity or time);
- "unsupported": the CONTEXT does not say it.
The ANSWER may be written in another language (e.g. Spanish) while the CONTEXT is in English: a faithful translation of the CONTEXT counts as supported.
Return JSON: {"claims": [{"claim": "...", "verdict": "supported" | "contradicted" | "unsupported"}]}"""

_VERDICT = {"correct": 1.0, "partial": 0.5, "incorrect": 0.0}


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
    la lista de afirmaciones con el veredicto, para poder revisarlas a mano."""
    claims = _json(judge, FAITHFULNESS_SYSTEM, f"CONTEXT:\n{context}\n\nANSWER:\n{answer}").get("claims", [])
    if not claims:
        return None, []
    return sum(bool(c.get("supported")) for c in claims) / len(claims), claims


def judge_faithfulness_strict(judge, context: str, answer: str) -> tuple[float | None, bool, list]:
    """Como `judge_faithfulness`, pero marca tambien las contradicciones.
    Devuelve (fraccion apoyada, hay alguna contradiccion, afirmaciones)."""
    claims = _json(judge, FAITHFULNESS_STRICT_SYSTEM, f"CONTEXT:\n{context}\n\nANSWER:\n{answer}").get("claims", [])
    if not claims:
        return None, False, []
    verdicts = [str(c.get("verdict", "")).lower() for c in claims]
    return (sum(v == "supported" for v in verdicts) / len(claims),
            any(v == "contradicted" for v in verdicts), claims)


# ----------------------------------------------------------------------------
# Ejecucion
# ----------------------------------------------------------------------------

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
        }
        if judge is not None and not r["refused"]:
            row["correctness"] = judge_correctness(judge, it["question"], it["reference"], r["raw_answer"])
            row["relevant"] = judge_relevance(judge, it["question"], r["raw_answer"])
            row["faithfulness"], row["claims"] = judge_faithfulness(
                judge, bot.build_context(r["context_ids"]), r["raw_answer"])
        elif judge is not None:
            row.update(correctness=0.0, relevant=False, faithfulness=None, claims=[])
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
        })
    return rows


def error_source(row: dict) -> str | None:
    """Para una pregunta respondible que falla (no es del todo correcta o se abstiene):
      - 'umbral'       : se respondio "no lo se" por el umbral, sin llamar al LLM;
      - 'recuperacion' : la receta fuente no estaba en el contexto del LLM;
      - 'generacion'   : la receta fuente estaba en el contexto y el LLM no la uso bien.
    None si la respuesta es correcta."""
    if not row["refused"] and row.get("correctness", 0.0) >= 1.0:
        return None
    if row.get("gated"):
        return "umbral"
    return "generacion" if row["source_id"] in row["context_ids"] else "recuperacion"


# ----------------------------------------------------------------------------
# Segundo juez sobre las respuestas guardadas
# ----------------------------------------------------------------------------

def rejudge(rows: list[dict], judge, doc_texts: dict[str, str], max_words: int = 350,
            strict_faithfulness: bool = True) -> list[dict]:
    """Juzga de nuevo las respuestas de results/generation_answerable.jsonl con otro
    juez. Las abstenciones puntuan igual que en `run_answerable`."""
    out = []
    for r in rows:
        j = {"id": r["id"], "lang": r["lang"]}
        if r["refused"]:
            j.update(correctness=0.0, relevant=False, faithfulness=None, contradiction=False, claims=[])
        else:
            ctx = build_context(r["context_ids"], doc_texts, max_words)
            j["correctness"] = judge_correctness(judge, r["question"], r["reference"], r["raw_answer"])
            j["relevant"] = judge_relevance(judge, r["question"], r["raw_answer"])
            if strict_faithfulness:
                j["faithfulness"], j["contradiction"], j["claims"] = judge_faithfulness_strict(judge, ctx, r["raw_answer"])
            else:
                j["faithfulness"], j["claims"] = judge_faithfulness(judge, ctx, r["raw_answer"])
        out.append(j)
    return out


def compare_judges(rows: list[dict], other: list[dict]) -> dict:
    """Acuerdo por pregunta entre el juez original (campos de `rows`) y otro (`other`)."""
    o = {x["id"]: x for x in other}
    pairs = [(r, o[r["id"]]) for r in rows if r["id"] in o and not r["refused"]]
    fiel = lambda f: f is not None and f >= 1.0
    return {
        "respuestas comparadas": len(pairs),
        "correccion: mismo veredicto": sum(a.get("correctness") == b.get("correctness") for a, b in pairs),
        "correccion media (original / segundo juez)": (
            round(statistics.mean(r.get("correctness", 0.0) for r in rows), 3),
            round(statistics.mean(x.get("correctness", 0.0) for x in other), 3)),
        "relevancia: mismo veredicto": sum(bool(a.get("relevant")) == bool(b.get("relevant")) for a, b in pairs),
        "fidelidad (100 % apoyada): mismo veredicto": sum(fiel(a.get("faithfulness")) == fiel(b.get("faithfulness")) for a, b in pairs),
        "discrepan en correccion": [a["id"] for a, b in pairs if a.get("correctness") != b.get("correctness")],
        "con contradiccion (segundo juez)": [b["id"] for _, b in pairs if b.get("contradiction")],
    }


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
        # Requisito 2: no responder si no hay informacion
        "Abstencion: dice 'no lo se' sin informacion en la base (%)": _pct(r["refused"] for r in unanswerable),
        "Abstencion: ...de ellas por el umbral, sin LLM (%)": _pct(r["gated"] for r in unanswerable),
        "Abstencion: ...con la frase exacta de 'no lo se' (%)": _pct(
            r["gated"] or any(m.rstrip(".").lower() in r["raw_answer"].lower() for m in REFUSALS.values())
            for r in unanswerable),
        "Abstencion indebida en respondibles (%)": _pct(r["refused"] for r in ans),
        "Abstencion indebida: ...de ellas por el umbral (n)": sum(r["refused"] and r["gated"] for r in ans),
        # Cobertura documental: respondidas con al menos una cita valida
        "Cobertura documental: respondidas con cita a la base (%)": _pct(
            (not r["refused"]) and bool(r["cited_ids"]) for r in ans),
        # Requisito 3: idioma de la pregunta
        "Idioma: respuesta en el idioma de la pregunta (%)": _pct(r["answer_lang"] == r["lang"] for r in ans + unanswerable),
        # Sin las abstenciones por umbral, que son una frase fija
        "Idioma: ...solo respuestas escritas por el LLM (%)": _pct(
            r["answer_lang"] == r["lang"] for r in ans + unanswerable if not r["gated"]),
        # Calidad (juez LLM)
        "Fidelidad media, FactScore (0-1)": round(statistics.mean(faith), 3) if faith else float("nan"),
        "Fidelidad: respuestas 100 % apoyadas (%)": _pct(f == 1.0 for f in faith) if faith else float("nan"),
        "Relevancia (%)": _pct(r.get("relevant", False) for r in answered) if judged else float("nan"),
        "Correccion frente a la referencia (0-1)": round(statistics.mean(r.get("correctness", 0.0) for r in ans), 3) if judged else float("nan"),
        "Fuente en el contexto (%)": _pct(r["source_id"] in r["context_ids"] for r in ans),
        "Fallos por recuperacion / generacion / umbral": (
            f"{errors.count('recuperacion')} / {errors.count('generacion')} / {errors.count('umbral')}" if judged else "-"),
        # Tiempo de respuesta
        "Tiempo total medio (s)": round(statistics.mean(times), 2),
        "Tiempo total p50 / p90 (s)": f"{_q(times, .5):.2f} / {_q(times, .9):.2f}",
        "Generacion media (s)": round(statistics.mean(gen_times), 2) if gen_times else float("nan"),
        "Recuperacion media (s)": round(statistics.mean(r["t_retrieval"] for r in ans), 3),
    }


# ----------------------------------------------------------------------------
# Intervalos de confianza (bootstrap sobre las preguntas)
# ----------------------------------------------------------------------------

def bootstrap_ci(values, n_boot: int = 10_000, seed: int = 2026, alpha: float = 0.05) -> tuple[float, float, float]:
    """Media e intervalo de confianza (bootstrap de percentiles sobre las preguntas)."""
    xs = [float(v) for v in values]
    if not xs:
        return float("nan"), float("nan"), float("nan")
    rng = random.Random(seed)
    n = len(xs)
    means = sorted(sum(xs[rng.randrange(n)] for _ in range(n)) / n for _ in range(n_boot))
    lo, hi = means[int(alpha / 2 * n_boot)], means[int((1 - alpha / 2) * n_boot) - 1]
    return statistics.mean(xs), lo, hi


def bootstrap_table(answerable: list[dict], n_boot: int = 10_000, seed: int = 2026) -> list[dict]:
    """Media [IC 95 %] por idioma de las metricas por pregunta de las respondibles."""
    metrics = {
        "Correccion (0-1)": lambda r: r.get("correctness", 0.0),
        "Fuente en el contexto": lambda r: r["source_id"] in r["context_ids"],
        "Cita la receta fuente": lambda r: r["source_id"] in r["cited_ids"],
        "Fidelidad (respondidas)": lambda r: r.get("faithfulness"),
    }
    rows = []
    for name, f in metrics.items():
        row = {"metrica": name}
        for lang in ("en", "es", "todas"):
            vals = [f(r) for r in answerable if lang == "todas" or r["lang"] == lang]
            vals = [v for v in vals if v is not None]
            m, lo, hi = bootstrap_ci(vals, n_boot, seed)
            row[lang] = f"{m:.2f} [{lo:.2f}, {hi:.2f}] (n={len(vals)})"
        rows.append(row)
    return rows
