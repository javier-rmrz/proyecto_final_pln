"""
Eleccion de k, prompt y umbral con el CONJUNTO DE VALIDACION (Hito 2, bloque 4).

Las preguntas de validacion (`data/val_answerable.jsonl`, `data/val_unanswerable.jsonl`)
son de recetas distintas de las de `qa_eval`, asi que elegir aqui la configuracion no
contamina la evaluacion final.

Cada configuracion se ejecuta SIN umbral (`min_score=0`): el LLM ve siempre el
contexto. El umbral se simula despues con `eval_generation.apply_threshold`, porque el
coseno del mejor fragmento no depende ni del prompt ni de k.

Uso (desde Hito2/, con UC3M_LLM_KEY en el entorno):
    python -m rag.validation k5_base k5_quote k5_en_translate
    python -m rag.validation k3_base k10_base
Los resultados se guardan en results/validacion/<config>_{answerable,unanswerable}.jsonl
y una configuracion ya guardada no se repite.
"""

from __future__ import annotations

import json
import pathlib
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT_DIR = ROOT / "Hito2/results/validacion"
VAL_ANS = ROOT / "Hito2/data/val_answerable.jsonl"
VAL_UNANS = ROOT / "Hito2/data/val_unanswerable.jsonl"

# nombre -> (k, variante de prompt, idiomas). "en_translate" solo cambia las preguntas
# que no estan en ingles: las de ingles son las mismas que con "base".
CONFIGS = {
    "k5_base": (5, "base", ("en", "es")),
    "k3_base": (3, "base", ("en", "es")),
    "k10_base": (10, "base", ("en", "es")),
    "k5_quote": (5, "quote", ("en", "es")),
    "k5_en_translate": (5, "en_translate", ("es",)),
}


def load_jsonl(path) -> list[dict]:
    return [json.loads(l) for l in open(path, encoding="utf-8")]


def paths(name: str) -> tuple[pathlib.Path, pathlib.Path]:
    return OUT_DIR / f"{name}_answerable.jsonl", OUT_DIR / f"{name}_unanswerable.jsonl"


def load_results(name: str) -> tuple[list[dict], list[dict]] | None:
    pa, pu = paths(name)
    if not (pa.exists() and pu.exists()):
        return None
    return load_jsonl(pa), load_jsonl(pu)


def with_english_from(base: tuple[list[dict], list[dict]], only_es: tuple[list[dict], list[dict]]):
    """Completa una configuracion que solo se ejecuto en espanol con las filas en
    ingles de otra (para "en_translate", identica a "base" en ingles)."""
    return tuple([r for r in b if r["lang"] == "en"] + o for b, o in zip(base, only_es))


def run_config(name: str, ranker, dense, doc_texts, llm, judge, translation_cache: dict | None = None):
    from .chatbot import RAGChatbot, RAGConfig
    from .eval_generation import run_answerable, run_unanswerable

    k, variant, langs = CONFIGS[name]
    bot = RAGChatbot(ranker=ranker, dense=dense, doc_texts=doc_texts, llm=llm,
                     config=RAGConfig(k_docs=k, min_score=0.0, translate_queries=True, prompt=variant))
    if translation_cache is not None:
        bot.translation_cache = translation_cache
    ans = [x for x in load_jsonl(VAL_ANS) if x["lang"] in langs]
    unans = [x for x in load_jsonl(VAL_UNANS) if x["lang"] in langs]
    rows_a = run_answerable(bot, ans, judge=judge)
    rows_u = run_unanswerable(bot, unans)
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for path, rows in zip(paths(name), (rows_a, rows_u)):
        with open(path, "w", encoding="utf-8") as f:
            for r in rows:
                f.write(json.dumps(r, ensure_ascii=False) + "\n")
    return rows_a, rows_u


def threshold_curve(ans: list[dict], unans: list[dict], thresholds) -> list[dict]:
    """Para cada umbral: respondibles bloqueadas por el umbral (falsos rechazos),
    correccion media de las respondibles, y sin respuesta en las que dice 'no lo se'
    (por el umbral o por el LLM)."""
    from .eval_generation import apply_threshold

    out = []
    for t in thresholds:
        a, u = apply_threshold(ans, t), apply_threshold(unans, t)
        n_far = sum(r["type"] == "far" for r in u)
        out.append({
            "umbral": round(t, 3),
            "respondibles bloqueadas": sum(r["gated"] for r in a),
            "abstención indebida (total)": sum(r["refused"] for r in a),
            "corrección media": round(sum(r.get("correctness", 0.0) for r in a) / len(a), 3),
            "sin respuesta: 'no lo sé'": sum(r["refused"] for r in u),
            "...por el umbral": sum(r["gated"] for r in u),
            "fuera de dominio: 'no lo sé'": f"{sum(r['refused'] for r in u if r['type'] == 'far')}/{n_far}",
            "platos ausentes: 'no lo sé'": f"{sum(r['refused'] for r in u if r['type'] == 'near')}/{len(u) - n_far}",
        })
    return out


def _main(names: list[str]) -> None:
    sys.path.insert(0, str(ROOT / "Hito1"))
    from src.corpus import load_jsonl as load_corpus

    from .chunking import whole_documents
    from .dense import DenseRetriever, Embedder, build_index
    from .hybrid import RerankedRetriever
    from .llm import UC3M_URL, LLMClient, uc3m_key

    docs = load_corpus(ROOT / "Hito1/data/corpus_foodcom.jsonl")
    doc_texts = {d["doc_id"]: d["text"] for d in docs}
    emb = Embedder("BAAI/bge-m3", batch_size=16)
    idx, _ = build_index(emb, whole_documents(docs), ROOT / "Hito2/index", "whole",
                         cache_dir=ROOT / "Hito2/index/cache")
    dense = DenseRetriever(emb, idx)
    reranker = RerankedRetriever(dense, doc_texts, depth=30)
    judge = LLMClient(model="qwen3:8b", base_url=UC3M_URL, api_key=uc3m_key(), temperature=0.0,
                      num_ctx=8192, timeout=300)
    cache: dict = {}
    for name in names:
        if load_results(name) is not None:
            print(f"{name}: ya existe, no se repite", flush=True)
            continue
        k = CONFIGS[name][0]
        llm = LLMClient(model="llama3.1:8b", base_url=UC3M_URL, api_key=uc3m_key(), temperature=0.0,
                        top_p=0.9, num_ctx=8192 if k > 5 else 6144)
        t0 = time.perf_counter()
        rows_a, rows_u = run_config(name, reranker, dense, doc_texts, llm, judge, cache)
        print(f"{name}: {len(rows_a)} respondibles + {len(rows_u)} sin respuesta en "
              f"{(time.perf_counter() - t0) / 60:.1f} min", flush=True)


if __name__ == "__main__":
    _main(sys.argv[1:] or list(CONFIGS))
