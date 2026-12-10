"""
Chatbot RAG sobre el corpus de recetas (Hito 2, aplicacion A).

El prompt incluye los fragmentos recuperados con su identificador (`<doc_id>_c00`,
el mismo que `source_chunk` en `queries.jsonl`) y pide al modelo que (1) responda
solo con la informacion del contexto, (2) cite los fragmentos en los que se apoya
y (3) diga explicitamente que no lo sabe cuando el contexto no tiene la respuesta.

Requisitos funcionales de la aplicacion A y como se cumplen:

  1. "Las respuestas deben incluir el documento o los documentos que sustentan la
     respuesta": cada dato lleva su cita entre corchetes ([recipe_123_c00]); las
     citas se validan (solo cuentan las de fragmentos que estaban en el contexto;
     las demas se quitan) y al final se anade la lista de fuentes con su titulo.
  2. "Si la base de datos no contiene un documento relevante, el chatbot no debe
     proporcionar una respuesta": doble barrera.
       a) Umbral de relevancia: si la similitud coseno del mejor fragmento es menor
          que `min_score`, se responde "no lo se" SIN llamar al LLM.
       b) Si hay candidatos pero no contienen la respuesta, el prompt obliga al LLM
          a contestar exactamente con el mensaje de "no lo se".
  3. "Las respuestas deben estar en el mismo idioma que la pregunta": se detecta el
     idioma de la pregunta (langdetect) y se le indica al LLM de forma explicita;
     el mensaje de "no lo se" tambien va en ese idioma. Para buscar, la pregunta se
     traduce al ingles con el mismo LLM (`translate_queries`), porque sin traducir la
     recuperacion en espanol es mucho peor. La respuesta se genera con la pregunta
     original.
"""

from __future__ import annotations

import re
import time
from dataclasses import dataclass

LANG_NAMES = {
    "en": "English", "es": "Spanish", "fr": "French", "it": "Italian",
    "de": "German", "pt": "Portuguese", "ca": "Catalan",
}

REFUSALS = {
    "en": "I don't know: the available recipes do not contain that information.",
    "es": "No lo sé: las recetas disponibles no contienen esa información.",
}

SYSTEM_PROMPT = """You are a cooking assistant that answers questions using ONLY the recipe fragments given in the CONTEXT. Each fragment starts with its ID in square brackets.

Rules:
1. Answer only with information that appears in the CONTEXT. Do not add ingredients, quantities, times or steps from your own knowledge.
2. Cite the fragments you rely on with their ID in square brackets right after the information, for example: "Bake for 20 minutes [recipe_123_c00]." Mention the recipe title the first time you cite it.
3. If the CONTEXT does not contain the answer, say that you do not know, with exactly this sentence and nothing else: "{refusal}". If the question asks about a specific dish and no fragment in the CONTEXT is for that dish, the CONTEXT does not contain the answer: do not answer with a different dish.
4. The user writes in {language}. Write the whole answer in {language}: the recipes are in English, so TRANSLATE into {language} everything you take from them (do not copy English sentences). Only recipe titles and IDs stay as they are.
5. Be concise and practical: answer the question directly; use a short list for ingredients or steps if it helps."""

USER_TEMPLATE = """CONTEXT:
{context}

QUESTION: {question}

Answer in {language}, citing the fragment IDs:"""

# Acepta tanto el id del fragmento (recipe_123_c00) como el del documento (recipe_123).
_ID_RE = re.compile(r"recipe_\d+(?:_c\d+)?")


def doc_of(cited_id: str) -> str:
    """recipe_123_c00 -> recipe_123 (las metricas se calculan a nivel de documento)."""
    return re.sub(r"_c\d+$", "", cited_id)


def chunk_id(doc_id: str) -> str:
    """Cada receta es un unico fragmento (decision del Hito 1)."""
    return f"{doc_id}_c00"


def detect_language(text: str) -> str:
    """Codigo ISO del idioma de la pregunta (por defecto 'en')."""
    try:
        from langdetect import DetectorFactory, detect_langs

        DetectorFactory.seed = 0
        best = detect_langs(text)[0]
        return best.lang if best.prob >= 0.5 else "en"
    except Exception:
        return "en"


# No se dice que la pregunta sea de cocina: si no, ante preguntas de otro tema el
# modelo no traduce y contesta con una excusa.
TRANSLATE_PROMPT = """Translate the user's question into English. It will be used as the query of a recipe search engine. Keep dish names, ingredients and quantities. Translate it even if it is not about cooking. Output only the English translation, with no introduction, quotes or comments."""

# Introducciones del tipo "Here is the translation:".
_TRANSLATION_PREAMBLE = re.compile(
    r"^\s*(here is|here's|sure|the translation|translation|english translation)\b[^:\n]*:\s*",
    re.IGNORECASE,
)


def clean_translation(text: str) -> str:
    """Quita la introduccion, las lineas sobrantes y las comillas de la traduccion."""
    text = _TRANSLATION_PREAMBLE.sub("", text.strip())
    lines = [l.strip() for l in text.splitlines() if l.strip()]
    text = lines[0] if lines else ""
    return text.strip().strip('"“”\'').strip()


def translate_to_english(question: str, llm) -> tuple[str, float]:
    """Traduce la pregunta al ingles (idioma del corpus) solo para la RECUPERACION."""
    text, info = llm.chat(TRANSLATE_PROMPT, question)
    return clean_translation(text) or question, info["latency_s"]


def build_context(doc_ids: list[str], doc_texts: dict[str, str], max_words: int = 350) -> str:
    """Contexto del LLM: cada receta con su id, cortada a `max_words` palabras.
    El juez la usa para reconstruir el contexto de una respuesta guardada."""
    parts = []
    for d in doc_ids:
        words = doc_texts[d].split(" ")
        parts.append(f"[{chunk_id(d)}]\n" + " ".join(words[:max_words]))
    return "\n\n".join(parts)


def refusal_message(lang: str) -> str:
    return REFUSALS.get(lang, REFUSALS["en"])


# Comienzos con los que el LLM dice que no sabe (a veces completa la frase a su manera).
_REFUSAL_PREFIXES = (
    "i don't know", "i do not know", "no lo sé", "no lo se",
    "i'm sorry, i don't have information", "lo siento, no tengo información",
)


# Otras formas en que el LLM dice que no tiene la informacion (sin usar la frase
# exacta). Solo cuentan si la respuesta NO cita ningun fragmento.
_NO_INFO_PATTERNS = (
    "no hay receta", "no hay recetas", "no hay información", "no se menciona",
    "en el contexto proporcionado", "no contienen", "no contiene",
    "there is no recipe", "there are no recipes", "no information", "not in the context",
    "the context does not", "the provided context", "do not contain", "does not contain",
)


def is_refusal(answer: str, lang: str = "en") -> bool:
    norm = answer.lower().strip().replace("’", "'")
    if norm.startswith(_REFUSAL_PREFIXES) or any(
        msg.lower().rstrip(".") in norm for msg in REFUSALS.values()
    ):
        return True
    return not _ID_RE.search(norm) and any(p in norm for p in _NO_INFO_PATTERNS)


@dataclass
class RAGConfig:
    k_docs: int = 5                  # fragmentos (= recetas) en el contexto
    min_score: float = 0.579         # umbral de similitud coseno (calibrado en el notebook)
    max_words_per_doc: int = 350     # palabras por receta en el contexto (se cortan el 2,1 %)
    translate_queries: bool = True   # traducir al ingles las preguntas en otro idioma para buscar


class RAGChatbot:
    def __init__(self, ranker, dense, doc_texts: dict[str, str], llm, config: RAGConfig | None = None):
        """
        ranker   : retriever que ordena recetas (el DenseRetriever en la configuracion
                   final; puede ser el hibrido o el reranker).
        dense    : DenseRetriever; su similitud coseno es la senal de relevancia
                   (calibrada) para decidir si hay o no informacion en la base.
        doc_texts: {doc_id: texto completo de la receta}.
        llm      : LLMClient (temperatura 0).
        """
        self.ranker = ranker
        self.dense = dense
        self.doc_texts = doc_texts
        self.llm = llm
        self.cfg = config or RAGConfig()

    def _title(self, doc_id: str) -> str:
        return self.doc_texts[doc_id].splitlines()[0].strip()

    def build_context(self, doc_ids: list[str]) -> str:
        return build_context(doc_ids, self.doc_texts, self.cfg.max_words_per_doc)

    def answer(self, question: str) -> dict:
        t0 = time.perf_counter()
        lang = detect_language(question)
        search_query, t_tr = question, 0.0
        if lang != "en" and self.cfg.translate_queries:
            search_query, t_tr = translate_to_english(question, self.llm)
        ranked = self.ranker.search(search_query, self.cfg.k_docs)
        doc_ids = [d for d, _ in ranked]
        # Coseno del mejor fragmento; si el ranker es el denso, sale de la misma busqueda.
        best_score = ranked[0][1] if self.ranker is self.dense else self.dense.search(search_query, 1)[0][1]
        t_ret = time.perf_counter() - t0

        out = {
            "question": question,
            "search_query": search_query,
            "t_translation": t_tr,
            "language": lang,
            "max_score": best_score,
            "context_ids": doc_ids,
            "t_retrieval": t_ret,
            "t_generation": 0.0,
        }

        # Barrera a): nada suficientemente parecido en la base -> "no lo se" sin LLM.
        if best_score < self.cfg.min_score:
            out.update(
                answer=refusal_message(lang), raw_answer="", refused=True, gated=True,
                cited_ids=[], invalid_ids=[], t_total=time.perf_counter() - t0,
            )
            return out

        language = LANG_NAMES.get(lang, "the language of the question")
        system = SYSTEM_PROMPT.format(refusal=refusal_message(lang), language=language)
        user = USER_TEMPLATE.format(
            context=self.build_context(doc_ids), question=question, language=language
        )
        raw, info = self.llm.chat(system, user)

        cited_raw = list(dict.fromkeys(_ID_RE.findall(raw)))
        cited_docs = list(dict.fromkeys(doc_of(c) for c in cited_raw))
        valid = [d for d in cited_docs if d in doc_ids]
        invalid = [d for d in cited_docs if d not in doc_ids]
        refused = is_refusal(raw, lang)

        answer = raw
        for c in cited_raw:  # no se muestran citas a fragmentos que no estaban en el contexto
            if doc_of(c) in invalid:
                answer = answer.replace(f"[{c}]", "")
        if valid and not refused:
            label = "Fuentes" if lang == "es" else "Sources"
            answer += f"\n\n{label}:\n" + "\n".join(f"- [{chunk_id(d)}] {self._title(d)}" for d in valid)

        out.update(
            answer=answer, raw_answer=raw, refused=refused, gated=False,
            cited_ids=valid, invalid_ids=invalid,
            t_generation=info["latency_s"], t_total=time.perf_counter() - t0,
            output_tokens=info.get("output_tokens"),
        )
        return out
