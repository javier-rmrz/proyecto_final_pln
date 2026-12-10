"""
Embeddings de los pasajes del indice, calculados en GPU (Google Colab, T4).

En CPU, codificar las 10.000 recetas con `bge-m3` lleva ~90 min, y el experimento de
fragmentacion necesita ademas los indices por fragmentos. Este script los calcula en
una GPU y guarda, para cada indice, una matriz `.npy` (vectores normalizados, float32)
y un `.jsonl` con los metadatos de cada fila (chunk_id, doc_id, title, position, text).
El notebook los carga despues en ChromaDB con `rag.dense.build_index(..., cache_dir=...)`
(copiandolos antes en `Hito2/index/cache/`), sin volver a calcular nada en local.

Uso en Colab, con el repositorio clonado:
    python Hito2/colab/embed_corpus.py --corpus Hito1/data/corpus_foodcom.jsonl --out /content/cache

Se usa float32 (como en CPU) para que las similitudes coincidan con las de las
consultas, que se codifican en local.
"""

from __future__ import annotations

import argparse
import json
import pathlib
import sys
import time

import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))  # Hito2/ (paquete rag)
from rag.chunking import chunk_corpus, whole_documents  # noqa: E402
from rag.dense import Embedder, collection_name  # noqa: E402

# (modelo, variante, max_words): max_words=None -> receta completa (un fragmento).
JOBS = [
    ("BAAI/bge-m3", "whole", None),
    ("intfloat/multilingual-e5-base", "whole", None),
    ("BAAI/bge-m3", "c200", 200),
    ("BAAI/bge-m3", "c100", 100),
]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--corpus", default="corpus_foodcom.jsonl")
    ap.add_argument("--out", default="cache")
    ap.add_argument("--batch-size", type=int, default=32)
    args = ap.parse_args()

    out = pathlib.Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    docs = [json.loads(l) for l in open(args.corpus, encoding="utf-8")]
    print(f"{len(docs)} recetas", flush=True)

    embedders: dict[str, Embedder] = {}
    for model, variant, max_words in JOBS:
        name = collection_name(model, variant)
        if (out / f"{name}.npy").exists():
            print(f"{name}: ya calculado", flush=True)
            continue
        if model not in embedders:
            embedders[model] = Embedder(model, device="cuda", batch_size=args.batch_size)
        emb = embedders[model]
        chunks = (whole_documents(docs) if max_words is None
                  else chunk_corpus(docs, max_words=max_words, overlap_sentences=1))
        t0 = time.perf_counter()
        vecs = np.asarray(emb.encode_passages([c.text for c in chunks]), dtype=np.float32)
        secs = time.perf_counter() - t0
        np.save(out / f"{name}.npy", vecs)
        with open(out / f"{name}.jsonl", "w", encoding="utf-8") as f:
            for c in chunks:
                f.write(json.dumps({"chunk_id": c.chunk_id, "doc_id": c.doc_id, "title": c.title,
                                    "position": c.position, "text": c.text}, ensure_ascii=False) + "\n")
        print(f"{name}: {len(chunks)} pasajes, dim {vecs.shape[1]}, {secs / 60:.1f} min en GPU", flush=True)


if __name__ == "__main__":
    main()
