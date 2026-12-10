"""
Segundo juez y BERTScore (mejora #10): ¿cuánto se puede fiar uno del juez LLM?

* `compare_judges`: acuerdo entre dos jueces LLM (p. ej. `qwen3:8b`, el de la
  evaluación, y `gemma2:9b`, de otra familia, juzgado con `rag.rejudge`) sobre las
  mismas respuestas: acuerdo bruto y kappa de Cohen en corrección, relevancia y
  fidelidad.
* `judges_vs_human`: cada juez frente a la revisión manual (`data/judge_check.csv`).
* `bertscore_scores`: BERTScore (F1) de cada respuesta frente a su referencia, con
  `xlm-roberta-large` (multilingüe), reescalado con la línea base del paquete para
  inglés (transformación lineal: no cambia el orden ni las correlaciones). Antes se
  normalizan los dos textos (sin citas ni puntuación final): en respuestas de pocas
  palabras, un punto final de más baja F1 de 1,0 a 0,87 sin reescalar. Las
  referencias están en inglés: en las preguntas en español la comparación es entre
  idiomas y da valores más bajos, así que BERTScore solo se compara dentro de cada
  idioma (`bertscore_by_verdict`).

Uso típico (desde `Hito2/`, después de `python -m rag.rejudge --model gemma2:9b ...`):

    python -m rag.judge_compare            # calcula y guarda results/bertscore_xlmr.jsonl
"""

from __future__ import annotations

import json
import pathlib
import re
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parents[2]
RESULTS = ROOT / "Hito2/results"
BERTSCORE_PATH = RESULTS / "bertscore_xlmr.jsonl"
BERTSCORE_MODEL = "xlm-roberta-large"
BERTSCORE_BASELINE_LANG = "en"  # línea base para reescalar (las referencias están en inglés)

_CITATION = re.compile(r"\s*\[[^\[\]]*_\d+(?:_c\d+)?\]")


def strip_citations(text: str) -> str:
    """Quita los ids citados ([recipe_123_c00]) para no puntuarlos frente a la referencia."""
    return _CITATION.sub("", text or "").strip()


def normalize(text: str) -> str:
    """Sin citas, espacios repetidos ni puntuación final (BERTScore es muy sensible a
    ella en textos de pocas palabras)."""
    return re.sub(r"\s+", " ", strip_citations(text)).strip().rstrip(".;:!").strip()


def load_jsonl(path) -> list[dict]:
    with open(path, encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


# ----------------------------------------------------------------------------
# Acuerdo entre jueces
# ----------------------------------------------------------------------------

def cohen_kappa(a: list, b: list) -> float:
    """Kappa de Cohen para dos listas de etiquetas (cualquier valor hashable)."""
    n = len(a)
    assert n == len(b) and n > 0
    po = sum(x == y for x, y in zip(a, b)) / n
    ca, cb = Counter(a), Counter(b)
    pe = sum(ca[k] * cb[k] for k in set(ca) | set(cb)) / n**2
    return float("nan") if pe == 1 else (po - pe) / (1 - pe)


def fully_faithful(row: dict) -> bool:
    """Lo que la revisión manual llama "fiel": todas las afirmaciones apoyadas."""
    return row.get("faithfulness") == 1.0


def _labels(row: dict) -> dict:
    return {
        "corrección (0 / 0,5 / 1)": row["correctness"],
        "correcta (= 1)": row["correctness"] == 1.0,
        "relevante": bool(row["relevant"]),
        "fiel (todo apoyado)": fully_faithful(row),
        "alguna contradicción": row.get("contradictions", 0) > 0,
    }


def compare_judges(rows_a: list[dict], rows_b: list[dict], name_a: str = "A", name_b: str = "B") -> list[dict]:
    """Una fila por etiqueta: cuántas veces da cada juez la etiqueta positiva (o la media
    de corrección), acuerdo bruto y kappa. Solo respuestas no abstenidas de las dos."""
    b = {r["id"]: r for r in rows_b}
    pairs = [(r, b[r["id"]]) for r in rows_a if r["id"] in b and not r["refused"]]
    out = []
    for key in _labels(pairs[0][0]):
        la = [_labels(x)[key] for x, _ in pairs]
        lb = [_labels(y)[key] for _, y in pairs]
        num = (lambda v: round(sum(v) / len(v), 3)) if key.startswith("corrección") else (lambda v: f"{sum(v)}/{len(v)}")
        out.append({"etiqueta": key, name_a: num(la), name_b: num(lb),
                    "acuerdo": f"{sum(x == y for x, y in zip(la, lb))}/{len(la)}",
                    "kappa": round(cohen_kappa(la, lb), 2)})
    return out


def disagreements(rows_a: list[dict], rows_b: list[dict], key: str = "correctness") -> list[str]:
    b = {r["id"]: r for r in rows_b}
    return [r["id"] for r in rows_a if r["id"] in b and not r["refused"] and r[key] != b[r["id"]][key]]


def judges_vs_human(human: list[dict], judges: dict[str, list[dict]]) -> list[dict]:
    """Coincidencia de cada juez con la revisión manual (si/no) en fidelidad y relevancia."""
    yes = lambda v: str(v).strip().lower() in ("si", "sí", "yes", "true", "1")
    done = [h for h in human if str(h.get("humano_fiel", "")).strip() and str(h.get("humano_relevante", "")).strip()]
    out = []
    for name, rows in judges.items():
        by_id = {r["id"]: r for r in rows}
        dis_f = [h["id"] for h in done if fully_faithful(by_id[h["id"]]) != yes(h["humano_fiel"])]
        dis_r = [h["id"] for h in done if bool(by_id[h["id"]]["relevant"]) != yes(h["humano_relevante"])]
        out.append({"juez": name, "revisadas": len(done),
                    "fiel según el juez": sum(fully_faithful(by_id[h["id"]]) for h in done),
                    "coincide en fidelidad": len(done) - len(dis_f), "discrepa (fidelidad)": dis_f,
                    "relevante según el juez": sum(bool(by_id[h["id"]]["relevant"]) for h in done),
                    "coincide en relevancia": len(done) - len(dis_r), "discrepa (relevancia)": dis_r})
    out.append({"juez": "humano", "revisadas": len(done),
                "fiel según el juez": sum(yes(h["humano_fiel"]) for h in done),
                "relevante según el juez": sum(yes(h["humano_relevante"]) for h in done)})
    return out


# ----------------------------------------------------------------------------
# BERTScore
# ----------------------------------------------------------------------------

def bertscore_scores(rows: list[dict], path=BERTSCORE_PATH, model_type: str = BERTSCORE_MODEL,
                     batch_size: int = 8) -> dict[str, float]:
    """F1 de BERTScore de cada respuesta no abstenida frente a su referencia (sin las citas).
    Se guarda en `path` y, si ya existe con todas las preguntas, se carga sin recalcular."""
    todo = [r for r in rows if not r["refused"]]
    path = pathlib.Path(path)
    if path.exists():
        cached = {r["id"]: r["bertscore_f1"] for r in load_jsonl(path)}
        if all(r["id"] in cached for r in todo):
            return cached
    from bert_score import score  # import diferido: carga torch y transformers

    cands = [normalize(r["raw_answer"]) for r in todo]
    refs = [normalize(r["reference"]) for r in todo]
    _, _, f1 = score(cands, refs, model_type=model_type, lang=BERTSCORE_BASELINE_LANG,
                     rescale_with_baseline=True, batch_size=batch_size, verbose=False)
    out = {r["id"]: round(float(f), 4) for r, f in zip(todo, f1)}
    with open(path, "w", encoding="utf-8") as f:
        for r in todo:
            f.write(json.dumps({"id": r["id"], "lang": r["lang"], "model": model_type, "rescaled": BERTSCORE_BASELINE_LANG,
                                "bertscore_f1": out[r["id"]]}, ensure_ascii=False) + "\n")
    return out


def spearman(x: list[float], y: list[float]) -> tuple[float, float]:
    """Correlación de Spearman y su p-valor."""
    from scipy.stats import spearmanr
    res = spearmanr(x, y)
    return float(res.statistic), float(res.pvalue)


def bertscore_by_verdict(rows: list[dict], bs: dict[str, float], judges: dict[str, list[dict]]) -> list[dict]:
    """Media de BERTScore según el veredicto de corrección de cada juez, por idioma, y
    correlación de Spearman entre BERTScore y la corrección del juez."""
    lang = {r["id"]: r["lang"] for r in rows}
    out = []
    for name, jrows in judges.items():
        for lg in ("en", "es"):
            js = [r for r in jrows if not r["refused"] and lang.get(r["id"]) == lg and r["id"] in bs]
            row = {"juez": name, "idioma": lg, "n": len(js)}
            for v, label in ((1.0, "correcta"), (0.5, "parcial"), (0.0, "incorrecta")):
                vals = [bs[r["id"]] for r in js if r["correctness"] == v]
                row[f"BERTScore {label}"] = f"{sum(vals) / len(vals):.3f} (n={len(vals)})" if vals else "—"
            rho, p = spearman([bs[r["id"]] for r in js], [r["correctness"] for r in js])
            row["Spearman"], row["p"] = round(rho, 2), round(p, 3)
            out.append(row)
    return out


def _main() -> None:
    rows = load_jsonl(RESULTS / "generation_answerable.jsonl")
    bs = bertscore_scores(rows)
    print(f"BERTScore ({BERTSCORE_MODEL}) de {len(bs)} respuestas guardado en {BERTSCORE_PATH}")


if __name__ == "__main__":
    _main()
