"""
Fragmentacion de las recetas para la recuperacion densa (Hito 2).

Cada receta del corpus tiene la forma:

    <Titulo>
    Ingredients: a, b, c, ...
    Instructions: Paso 1. Paso 2. ...

Los modelos de embeddings tienen un limite de contexto (256-512 sub-palabras), y
una receta larga (p99 = 424 palabras, maximo 1.189) quedaria truncada. Por eso se
fragmenta asi:

  - Se parte el texto en frases (y en lineas: titulo, ingredientes, instrucciones).
  - Se agrupan frases consecutivas hasta `max_words` palabras.
  - Entre fragmentos consecutivos se repiten las ultimas `overlap_sentences` frases
    (solapamiento) para no cortar un paso por la mitad.
  - Cada fragmento que no es el primero empieza con el TITULO de la receta, para que
    no pierda de que plato habla ("Bake 20 minutes" no dice nada por si solo).

Decision del grupo (ver MILESTONE_1): la unidad de indexacion es la RECETA COMPLETA,
un unico fragmento `<doc_id>_c00` (`whole_documents`). Las recetas son cortas (mediana
109 palabras, p99 424) y casi todas caben en un fragmento de 200-400 palabras.
`chunk_document` (fragmentos de ~300 palabras) se mantiene para COMPROBAR en el
notebook que partir las pocas recetas largas no mejora la recuperacion.
"""

from __future__ import annotations

import re
from dataclasses import dataclass

# Fin de frase: punto, exclamacion o interrogacion seguidos de espacio y mayuscula
# o digito. Evita partir en abreviaturas como "tsp." seguidas de minuscula.
_SENT_SPLIT = re.compile(r"(?<=[.!?])\s+(?=[A-Z0-9])")


@dataclass
class Chunk:
    chunk_id: str   # "<doc_id>_c<nn>" (mismo formato que source_chunk del Hito 1)
    doc_id: str
    title: str
    text: str
    position: int   # orden del fragmento dentro de la receta


def split_sentences(text: str) -> list[str]:
    """Parte un texto en frases, respetando primero los saltos de linea."""
    sentences: list[str] = []
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        sentences.extend(s.strip() for s in _SENT_SPLIT.split(line) if s.strip())
    return sentences


def chunk_document(
    doc_id: str,
    text: str,
    max_words: int = 300,
    overlap_sentences: int = 1,
) -> list[Chunk]:
    """Divide una receta en fragmentos de como maximo ~max_words palabras."""
    title = text.splitlines()[0].strip()
    body = split_sentences(text)[1:]  # la primera "frase" es el titulo

    chunks: list[Chunk] = []
    current: list[str] = []
    n_words = 0

    def flush() -> None:
        prefix = title if not chunks else f"{title} (continued)"
        chunk_text = prefix + "\n" + " ".join(current)
        chunks.append(
            Chunk(f"{doc_id}_c{len(chunks):02d}", doc_id, title, chunk_text, len(chunks))
        )

    for sent in body:
        w = len(sent.split())
        if current and n_words + w > max_words:
            flush()
            current = current[-overlap_sentences:] if overlap_sentences else []
            n_words = sum(len(s.split()) for s in current)
        current.append(sent)
        n_words += w

    if current or not chunks:
        flush()
    return chunks


def chunk_corpus(docs: list[dict], **kwargs) -> list[Chunk]:
    """Fragmenta todo el corpus (lista de {"doc_id","text"})."""
    out: list[Chunk] = []
    for d in docs:
        out.extend(chunk_document(d["doc_id"], d["text"], **kwargs))
    return out


def whole_documents(docs: list[dict]) -> list[Chunk]:
    """Variante SIN fragmentar (un 'fragmento' por receta), para comparar."""
    return [
        Chunk(f"{d['doc_id']}_c00", d["doc_id"], d["text"].splitlines()[0].strip(), d["text"], 0)
        for d in docs
    ]
