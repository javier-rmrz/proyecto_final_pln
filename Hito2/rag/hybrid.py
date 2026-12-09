"""
Busqueda HIBRIDA y RERANKING (Hito 2).

  - `HybridRetriever`: combina varios rankings (p. ej. BM25 del Hito 1 y la busqueda
    densa) con Reciprocal Rank Fusion (RRF): cada sistema aporta 1 / (k + posicion)
    a cada receta. No necesita normalizar puntuaciones de escalas distintas (coseno
    frente a BM25), solo usa posiciones.
  - `RerankedRetriever`: recupera los `depth` primeros candidatos con otro retriever
    y los reordena con un cross-encoder, que lee consulta y receta JUNTAS (mas
    preciso que comparar dos vectores, pero mas lento: solo se aplica al top).

Ambos exponen `search(query_text, top_k) -> [(doc_id, score)]`.
"""

from __future__ import annotations

from typing import Callable


class HybridRetriever:
    def __init__(
        self,
        components: list[tuple[object, Callable[[str], object]]],
        k_rrf: int = 60,
        depth: int = 100,
    ):
        """
        components: lista de (retriever, preprocesado). El preprocesado convierte el
        texto de la consulta en lo que espera ese retriever (lemas para BM25, el
        propio texto para el denso).
        """
        self.components = components
        self.k_rrf = k_rrf
        self.depth = depth

    def search(self, query: str, top_k: int) -> list[tuple[str, float]]:
        scores: dict[str, float] = {}
        for retriever, prep in self.components:
            for rank, (doc_id, _) in enumerate(retriever.search(prep(query), self.depth), 1):
                scores[doc_id] = scores.get(doc_id, 0.0) + 1.0 / (self.k_rrf + rank)
        ranked = sorted(scores.items(), key=lambda x: x[1], reverse=True)
        return ranked[:top_k]


class RerankedRetriever:
    def __init__(
        self,
        base,
        doc_texts: dict[str, str],
        model_name: str = "cross-encoder/ms-marco-MiniLM-L-6-v2",
        depth: int = 30,
        max_words: int = 300,
    ):
        from sentence_transformers import CrossEncoder

        self.base = base
        self.doc_texts = doc_texts
        self.model = CrossEncoder(model_name)
        self.depth = depth
        self.max_words = max_words

    def search(self, query: str, top_k: int) -> list[tuple[str, float]]:
        cands = [d for d, _ in self.base.search(query, self.depth)]
        pairs = [
            (query, " ".join(self.doc_texts[d].split()[: self.max_words])) for d in cands
        ]
        scores = self.model.predict(pairs)
        ranked = sorted(zip(cands, map(float, scores)), key=lambda x: x[1], reverse=True)
        return ranked[:top_k]
