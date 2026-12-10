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
     idioma de la pregunta (`lingua`, restringido a los idiomas de `LANG_NAMES`) y se
     le indica al LLM de forma explicita; el mensaje de "no lo se" tambien va en ese
     idioma. El modelo de embeddings es multilingue, asi que una pregunta en espanol
     se puede buscar tal cual contra las recetas en ingles, pero recupera mucho mejor
     si antes se traduce la consulta al ingles (`translate_queries`).

Las fuentes se listan con su titulo y el enlace a la receta en Food.com.
"""

from __future__ import annotations

import re
import time
from dataclasses import dataclass
from functools import lru_cache

LANG_NAMES = {
    "en": "English", "es": "Spanish", "fr": "French", "it": "Italian",
    "de": "German", "pt": "Portuguese", "ca": "Catalan",
}

REFUSALS = {
    "en": "I don't know: the available recipes do not contain that information.",
    "es": "No lo sé: las recetas disponibles no contienen esa información.",
    "fr": "Je ne sais pas : les recettes disponibles ne contiennent pas cette information.",
    "it": "Non lo so: le ricette disponibili non contengono questa informazione.",
    "de": "Ich weiß es nicht: Die verfügbaren Rezepte enthalten diese Information nicht.",
    "pt": "Não sei: as receitas disponíveis não contêm essa informação.",
    "ca": "No ho sé: les receptes disponibles no contenen aquesta informació.",
}

SOURCES_LABEL = {
    "en": "Sources", "es": "Fuentes", "fr": "Sources", "it": "Fonti",
    "de": "Quellen", "pt": "Fontes", "ca": "Fonts",
}

FOODCOM_URL = "https://www.food.com/recipe/{}"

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

# Variante "quote" (#14a): antes de responder, el modelo copia literalmente la frase
# de la receta que contesta la pregunta. Busca reducir los errores de lectura (decir
# que una receta no lleva queso cuando lleva cheddar). La evidencia no se muestra al
# usuario: solo la parte de ANSWER (con las citas y las fuentes).
QUOTE_RULE = """
6. Before answering, copy word for word from the CONTEXT the sentence or sentences that answer the question, and then answer. Use exactly this format, once, and write nothing after the answer:
EVIDENCE: "<sentence copied from the recipe>" [<ID>]
ANSWER: <your answer in {language}, following rules 1 to 5>
If no sentence in the CONTEXT answers the question, do not write EVIDENCE or ANSWER: write only the sentence of rule 3."""

QUOTE_USER_TEMPLATE = """CONTEXT:
{context}

QUESTION: {question}

Write the EVIDENCE line(s) and then the ANSWER in {language}, citing the fragment IDs:"""

# Variante "en_translate" (#13): para una pregunta que no esta en ingles, el LLM
# responde en ingles a la pregunta traducida (el idioma de las recetas) y despues se
# traduce la respuesta al idioma de la pregunta con otra llamada.
TRANSLATE_ANSWER_PROMPT = """Translate the user's text into {language}. It is the answer of a cooking assistant. Keep the IDs in square brackets (like [recipe_123_c00]) exactly as they are and in the same places, and keep recipe titles as they are. Output only the translation, nothing else."""

PROMPT_VARIANTS = ("base", "quote", "en_translate")

_ANSWER_LABEL = re.compile(r"^\s*\**\s*ANSWER\s*\**\s*:\s*\**", re.I | re.M)
_EVIDENCE_LINE = re.compile(r"^\s*\**\s*EVIDENCE\s*\**\s*:.*$", re.I | re.M)


def split_evidence(text: str) -> tuple[str, str]:
    """Separa la salida de la variante "quote" en (evidencia, respuesta)."""
    m = _ANSWER_LABEL.search(text)
    if m:
        # Solo la primera respuesta: a veces el modelo repite EVIDENCE/ANSWER con otra
        # receta o anade al final la frase de "no lo se".
        rest = text[m.end():]
        nxt = [x.start() for x in (_ANSWER_LABEL.search(rest), _EVIDENCE_LINE.search(rest)) if x]
        return text[: m.start()].strip(), rest[: min(nxt)].strip() if nxt else rest.strip()
    evidence = "\n".join(x.group(0).strip() for x in _EVIDENCE_LINE.finditer(text))
    return evidence, _EVIDENCE_LINE.sub("", text).strip()


# Al traducir una respuesta el LLM a veces traduce tambien el id ([receta_123_c00]).
_TRANSLATED_ID = re.compile(r"\[[^\W\d_]+_(\d+)(_c\d+)?\]")


def fix_translated_ids(text: str) -> str:
    """[receta_123_c00] -> [recipe_123_c00]"""
    return _TRANSLATED_ID.sub(lambda m: f"[recipe_{m.group(1)}{m.group(2) or ''}]", text)


# Acepta tanto el id del fragmento (recipe_123_c00) como el del documento (recipe_123).
_ID_RE = re.compile(r"recipe_\d+(?:_c\d+)?")


def doc_of(cited_id: str) -> str:
    """recipe_123_c00 -> recipe_123 (las metricas se calculan a nivel de documento)."""
    return re.sub(r"_c\d+$", "", cited_id)


def chunk_id(doc_id: str) -> str:
    """Cada receta es un unico fragmento (decision del Hito 1)."""
    return f"{doc_id}_c00"


def recipe_url(doc_id: str) -> str:
    """recipe_123 -> https://www.food.com/recipe/123"""
    return FOODCOM_URL.format(doc_id.removeprefix("recipe_"))


_MIN_CONFIDENCE = 0.6  # por debajo, un texto ASCII con el ingles segundo se toma como ingles


@lru_cache(maxsize=1)
def _lingua_detector():
    from lingua import IsoCode639_1, LanguageDetectorBuilder

    codes = [getattr(IsoCode639_1, c.upper()) for c in LANG_NAMES]
    return LanguageDetectorBuilder.from_iso_codes_639_1(*codes).with_preloaded_language_models().build()


def detect_language(text: str) -> str:
    """Codigo ISO 639-1 del idioma de un texto (pregunta o respuesta), por defecto 'en'.

    Se usa `lingua` restringido a los idiomas que el chatbot sabe nombrar
    (`LANG_NAMES`): langdetect, sin restriccion, fallaba en textos cortos (una
    pregunta en ingles salia como indonesio y "30-60 minutes" como rumano). Antes de
    detectar se quitan los ids de los fragmentos citados, que no son de ningun
    idioma. Es el mismo detector que usa la evaluacion para la metrica de idioma."""
    text = _ID_RE.sub(" ", text).strip()
    if not re.search(r"[^\W\d_]", text):  # sin letras: nada que detectar
        return "en"
    try:
        conf = _lingua_detector().compute_language_confidence_values(text)
    except ImportError:  # sin lingua instalado: langdetect como antes
        from langdetect import DetectorFactory, detect_langs

        DetectorFactory.seed = 0
        best = detect_langs(text)[0]
        return best.lang if best.prob >= 0.5 and best.lang in LANG_NAMES else "en"
    if not conf:
        return "en"
    codes = [c.language.iso_code_639_1.name.lower() for c in conf]
    # Textos muy cortos en ingles ("30-60 minutes", "1 stick soft butter") salen
    # dudosos entre ingles, frances y aleman: si el texto es ASCII (sin tildes ni
    # letras propias de otros idiomas), la confianza es baja y el ingles va segundo,
    # se toma ingles, que es el idioma del corpus.
    if codes[0] != "en" and text.isascii() and conf[0].value < _MIN_CONFIDENCE and codes[1:2] == ["en"]:
        return "en"
    return codes[0]


TRANSLATE_PROMPT = """Translate the user's cooking question into English for a recipe search engine. Keep dish names, ingredients and quantities. Output only the English translation, nothing else."""


def translate_to_english(question: str, llm) -> tuple[str, float]:
    """Traduce la pregunta al ingles (idioma del corpus) solo para la RECUPERACION."""
    text, info = llm.chat(TRANSLATE_PROMPT, question)
    return text.strip().strip('"'), info["latency_s"]


def refusal_message(lang: str) -> str:
    return REFUSALS.get(lang, REFUSALS["en"])


# Comienzos con los que el LLM dice que no sabe (a veces completa la frase a su manera).
_REFUSAL_PREFIXES = (
    "i don't know", "i do not know", "no lo sé", "no lo se",
    "i'm sorry, i don't have information", "lo siento, no tengo información",
    "je ne sais pas", "non lo so", "ich weiß es nicht", "ich weiß nicht", "não sei",
    "no ho sé", "no ho se",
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


def format_context(doc_ids: list[str], doc_texts: dict[str, str], max_words: int) -> str:
    """Contexto del prompt: cada receta (cortada a `max_words` palabras) tras su id.
    Funcion aparte para que el juez pueda reconstruir el mismo contexto a partir de
    los `context_ids` guardados (`rag.rejudge`)."""
    parts = []
    for d in doc_ids:
        words = doc_texts[d].split(" ")
        parts.append(f"[{chunk_id(d)}]\n{' '.join(words[:max_words])}")
    return "\n\n".join(parts)


@dataclass
class RAGConfig:
    k_docs: int = 5                  # fragmentos (= recetas) en el contexto
    min_score: float = 0.80          # umbral de similitud coseno (calibrado en el notebook)
    # Palabras de cada receta en el contexto. Con 350 se cortaban las recetas largas
    # (p99 = 424 palabras, max. 1.189); 5 recetas de ~1.000 palabras caben en num_ctx=6144.
    max_words_per_doc: int = 1000
    translate_queries: bool = False  # traducir al ingles las preguntas en otro idioma
    prompt: str = "base"             # "base", "quote" (#14a) o "en_translate" (#13)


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
        assert self.cfg.prompt in PROMPT_VARIANTS, self.cfg.prompt
        # Traducciones es->en ya hechas (temperatura 0: siempre la misma). Se puede
        # compartir entre varios bots para no repetir llamadas al comparar configuraciones.
        self.translation_cache: dict[str, tuple[str, float]] = {}

    def _title(self, doc_id: str) -> str:
        return self.doc_texts[doc_id].splitlines()[0].strip()

    def build_context(self, doc_ids: list[str]) -> str:
        return format_context(doc_ids, self.doc_texts, self.cfg.max_words_per_doc)

    def answer(self, question: str) -> dict:
        t0 = time.perf_counter()
        lang = detect_language(question)
        search_query, t_tr = question, 0.0
        if lang != "en" and self.cfg.translate_queries:
            if question not in self.translation_cache:
                self.translation_cache[question] = translate_to_english(question, self.llm)
            search_query, t_tr = self.translation_cache[question]
        hits = self.ranker.search(search_query, self.cfg.k_docs)
        doc_ids = [d for d, _ in hits]
        # La senal de relevancia es siempre el coseno del denso: si el ranker es el
        # propio denso se reutiliza su resultado en lugar de buscar dos veces.
        best_score = hits[0][1] if self.ranker is self.dense else self.dense.search(search_query, 1)[0][1]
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

        raw, extra, t_gen = self._generate(question, search_query, lang, doc_ids)
        info = {"latency_s": t_gen, "output_tokens": extra.pop("output_tokens", None)}

        refused = is_refusal(raw, lang)
        # En la variante "quote" tambien cuentan las citas de la evidencia (si responde).
        evidence = "" if refused else extra.get("evidence", "")
        cited_raw = list(dict.fromkeys(_ID_RE.findall(raw + "\n" + evidence)))
        cited_docs = list(dict.fromkeys(doc_of(c) for c in cited_raw))
        valid = [d for d in cited_docs if d in doc_ids]
        invalid = [d for d in cited_docs if d not in doc_ids]

        answer = raw
        for c in cited_raw:  # no se muestran citas a fragmentos que no estaban en el contexto
            if doc_of(c) in invalid:
                answer = re.sub(rf"\s*\[{c}\]", "", answer)
        if valid and not refused:
            label = SOURCES_LABEL.get(lang, SOURCES_LABEL["en"])
            answer += f"\n\n{label}:\n" + "\n".join(
                f"- [{chunk_id(d)}] {self._title(d)} ({recipe_url(d)})" for d in valid)

        out.update(
            answer=answer, raw_answer=raw, refused=refused, gated=False,
            cited_ids=valid, invalid_ids=invalid,
            t_generation=info["latency_s"], t_total=time.perf_counter() - t0,
            output_tokens=info.get("output_tokens"), **extra,
        )
        return out

    def _generate(self, question: str, search_query: str, lang: str, doc_ids: list[str]) -> tuple[str, dict, float]:
        """Llama al LLM segun la variante de prompt. Devuelve (respuesta que se muestra,
        campos extra para los resultados, segundos de generacion)."""
        context = self.build_context(doc_ids)
        variant = self.cfg.prompt
        if variant == "en_translate" and lang != "en":
            # Responde en ingles a la pregunta traducida y despues traduce la respuesta.
            system = SYSTEM_PROMPT.format(refusal=refusal_message("en"), language="English")
            user = USER_TEMPLATE.format(context=context, question=search_query, language="English")
            raw_en, info = self.llm.chat(system, user)
            if is_refusal(raw_en, "en"):
                return refusal_message(lang), {"raw_answer_en": raw_en, "output_tokens": info.get("output_tokens")}, info["latency_s"]
            language = LANG_NAMES.get(lang, "the language of the question")
            raw, info2 = self.llm.chat(TRANSLATE_ANSWER_PROMPT.format(language=language), raw_en)
            return fix_translated_ids(raw.strip()), {"raw_answer_en": raw_en, "output_tokens": info.get("output_tokens")}, info["latency_s"] + info2["latency_s"]

        language = LANG_NAMES.get(lang, "the language of the question")
        system = SYSTEM_PROMPT.format(refusal=refusal_message(lang), language=language)
        template = USER_TEMPLATE
        if variant == "quote":
            system += QUOTE_RULE.format(language=language)
            template = QUOTE_USER_TEMPLATE
        raw, info = self.llm.chat(system, template.format(context=context, question=question, language=language))
        if variant == "quote":
            evidence, shown = split_evidence(raw)
            return shown, {"evidence": evidence, "llm_output": raw, "output_tokens": info.get("output_tokens")}, info["latency_s"]
        return raw, {"output_tokens": info.get("output_tokens")}, info["latency_s"]
