"""
Recuperacion DENSA (Hito 2): sentence embeddings + base de datos vectorial (ChromaDB).

  - `Embedder`       : envuelve un modelo de sentence-transformers y aplica los
                       prefijos que cada modelo espera para consultas y pasajes.
  - `ChromaIndex`    : coleccion persistente de ChromaDB con distancia coseno.
  - `DenseRetriever` : busca fragmentos y los agrega a nivel de RECETA (la nota de
                       una receta es la del mejor de sus fragmentos), para poder
                       evaluarse con el mismo `queries.jsonl` que los baselines.

`DenseRetriever.search(query, top_k)` tiene la misma firma que los retrievers del
Hito 1 (devuelve [(doc_id, score)]), asi que reutiliza `evaluate` tal cual pasando
como preprocesado la funcion identidad (el modelo recibe el texto crudo).
"""

from __future__ import annotations

import pathlib
import re
import time

from .chunking import Chunk

# Prefijos que cada familia de modelos espera (ver sus model cards).
_PREFIXES = {
    "e5": ("query: ", "passage: "),
    "bge": ("Represent this sentence for searching relevant passages: ", ""),
}


def _family(model_name: str) -> str:
    name = model_name.lower()
    if "e5" in name:
        return "e5"            # multilingual-e5: "query: " / "passage: "
    if "bge" in name and "m3" not in name:
        return "bge"           # bge-*-en-v1.5: instruccion solo en la consulta
    return "plain"             # MiniLM, bge-m3: sin prefijos


class Embedder:
    """Modelo de sentence embeddings con prefijos de consulta/pasaje."""

    def __init__(self, model_name: str, device: str | None = None, batch_size: int = 64):
        from sentence_transformers import SentenceTransformer

        self.model_name = model_name
        self.model = SentenceTransformer(model_name, device=device)
        self.batch_size = batch_size
        self.q_prefix, self.p_prefix = _PREFIXES.get(_family(model_name), ("", ""))

    @property
    def dim(self) -> int:
        return self.model.get_sentence_embedding_dimension()

    def encode_passages(self, texts: list[str], show_progress: bool = False):
        return self.model.encode(
            [self.p_prefix + t for t in texts],
            batch_size=self.batch_size,
            normalize_embeddings=True,
            show_progress_bar=show_progress,
        )

    def encode_queries(self, texts: list[str]):
        return self.model.encode(
            [self.q_prefix + t for t in texts],
            batch_size=self.batch_size,
            normalize_embeddings=True,
        )


def collection_name(model_name: str, variant: str) -> str:
    """Nombre valido para Chroma a partir del modelo y la variante de fragmentado."""
    slug = re.sub(r"[^a-zA-Z0-9]+", "-", model_name.split("/")[-1]).strip("-").lower()
    return f"{slug}-{variant}"[:60]


class ChromaIndex:
    """Coleccion persistente de ChromaDB (distancia coseno)."""

    def __init__(self, path: str | pathlib.Path, name: str):
        import chromadb

        self.client = chromadb.PersistentClient(path=str(path))
        self.name = name
        self.collection = self.client.get_or_create_collection(
            name=name, configuration={"hnsw": {"space": "cosine"}}
        )

    def count(self) -> int:
        return self.collection.count()

    def reset(self) -> None:
        self.client.delete_collection(self.name)
        self.collection = self.client.get_or_create_collection(
            name=self.name, configuration={"hnsw": {"space": "cosine"}}
        )

    def add(self, chunks: list[Chunk], embeddings, batch: int = 4000) -> None:
        for i in range(0, len(chunks), batch):
            part = chunks[i : i + batch]
            self.collection.add(
                ids=[c.chunk_id for c in part],
                embeddings=[e.tolist() for e in embeddings[i : i + batch]],
                documents=[c.text for c in part],
                metadatas=[
                    {"doc_id": c.doc_id, "title": c.title, "position": c.position}
                    for c in part
                ],
            )

    def query(self, query_embedding, n_results: int) -> list[dict]:
        res = self.collection.query(
            query_embeddings=[query_embedding.tolist()],
            n_results=n_results,
            include=["metadatas", "distances", "documents"],
        )
        return [
            {
                "chunk_id": cid,
                "doc_id": meta["doc_id"],
                "title": meta["title"],
                "text": doc,
                "score": 1.0 - dist,  # similitud coseno
            }
            for cid, meta, dist, doc in zip(
                res["ids"][0], res["metadatas"][0], res["distances"][0], res["documents"][0]
            )
        ]


def load_cached_embeddings(cache_dir: str | pathlib.Path, name: str, chunks: list[Chunk]):
    """Vectores precalculados en GPU (`Hito2/colab/embed_corpus.py`) para la coleccion
    `name`, en el orden de `chunks`. Devuelve None si no hay cache o no coincide."""
    import json

    import numpy as np

    cache_dir = pathlib.Path(cache_dir)
    npy, meta = cache_dir / f"{name}.npy", cache_dir / f"{name}.jsonl"
    if not (npy.exists() and meta.exists()):
        return None
    vecs = np.load(npy)
    row = {json.loads(l)["chunk_id"]: i for i, l in enumerate(open(meta, encoding="utf-8"))}
    if any(c.chunk_id not in row for c in chunks):
        return None  # la cache es de otro corpus o de otro fragmentado
    return vecs[[row[c.chunk_id] for c in chunks]]


def build_index(
    embedder: Embedder,
    chunks: list[Chunk],
    path: str | pathlib.Path,
    variant: str,
    rebuild: bool = False,
    block: int = 500,
    verbose: bool = False,
    cache_dir: str | pathlib.Path | None = None,
) -> tuple[ChromaIndex, float]:
    """Crea (o reutiliza si ya esta completa) la coleccion. Devuelve (indice, segundos).

    Si `cache_dir` tiene los vectores ya calculados en GPU para esta coleccion
    (`Hito2/colab/embed_corpus.py`), los usa en lugar de codificar en local.

    Codifica por bloques de `block` fragmentos y los guarda al momento: si el proceso
    se corta (los modelos grandes tardan mas de una hora en CPU), al volver a llamarla
    continua con los fragmentos que faltan en lugar de empezar de cero."""
    name = collection_name(embedder.model_name, variant)
    index = ChromaIndex(path, name)
    if rebuild and index.count():
        index.reset()
    if index.count() == len(chunks):
        return index, 0.0
    done = set(index.collection.get(include=[])["ids"]) if index.count() else set()
    todo = [c for c in chunks if c.chunk_id not in done]
    cached = load_cached_embeddings(cache_dir, name, todo) if cache_dir else None
    t0 = time.perf_counter()
    for i in range(0, len(todo), block):
        part = todo[i : i + block]
        vecs = cached[i : i + block] if cached is not None else embedder.encode_passages([c.text for c in part])
        index.add(part, vecs)
        if verbose:
            print(f"  {embedder.model_name}: {len(done) + i + len(part)}/{len(chunks)} "
                  f"({(time.perf_counter() - t0) / 60:.1f} min)", flush=True)
    return index, time.perf_counter() - t0


class DenseRetriever:
    """Busqueda densa con agregacion de fragmentos a receta (max-pooling)."""

    def __init__(self, embedder: Embedder, index: ChromaIndex, chunks_per_doc: int = 4):
        self.embedder = embedder
        self.index = index
        self.chunks_per_doc = chunks_per_doc

    def search_chunks(self, query: str, n: int) -> list[dict]:
        q = self.embedder.encode_queries([query])[0]
        return self.index.query(q, n_results=n)

    def search(self, query: str, top_k: int) -> list[tuple[str, float]]:
        hits = self.search_chunks(query, n=top_k * self.chunks_per_doc)
        best: dict[str, float] = {}
        for h in hits:  # ya vienen ordenados por similitud
            if h["doc_id"] not in best:
                best[h["doc_id"]] = h["score"]
        return list(best.items())[:top_k]
