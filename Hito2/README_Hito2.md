# Hito 2 — Sistema RAG sobre recetas (Food.com)

Chatbot RAG (aplicación A del enunciado) sobre la misma colección, la misma unidad de indexación
(cada receta es un único fragmento `<doc_id>_c00`) y las mismas consultas (`Hito1/data/queries.jsonl`)
que el baseline del Hito 1. Recuperación densa con el modelo de embeddings **multilingüe**
`BAAI/bge-m3` en **ChromaDB** (coseno), traduciendo antes al inglés las preguntas en otro idioma
y reordenando los 30 primeros con un cross-encoder, y generación con un LLM de pesos abiertos (`llama3.1:8b`, temperatura 0) que
cita los fragmentos, dice "No lo sé" cuando el contexto no tiene la respuesta y responde en el
idioma de la pregunta. Resultados y decisiones en `MILESTONE_2.md`.

## Estructura

```
Hito2/
├── hito2_rag.ipynb            Notebook principal (ejecutado, con salidas)
├── rag/
│   ├── chunking.py            Unidad de indexación (receta completa) y fragmentación para el experimento
│   ├── dense.py               Sentence embeddings (prefijos por modelo) + ChromaDB (carga vectores precalculados)
│   ├── hybrid.py              Búsqueda híbrida (RRF de BM25 + denso) y re-ranking (cross-encoder)
│   ├── llm.py                 Cliente de la API de Ollama (local o servidor UC3M; clave en UC3M_LLM_KEY; reintentos)
│   ├── chatbot.py             Chatbot RAG: prompt (y variantes), umbral de relevancia, citas, idioma
│   ├── eval_generation.py     Generación de preguntas, jueces LLM, métricas por requisito, bootstrap y McNemar
│   ├── validation.py          Elección de k, prompt y umbral con el conjunto de validación
│   ├── rejudge.py             Vuelve a juzgar unos resultados guardados con otro juez (sin regenerar)
│   └── judge_compare.py       Acuerdo entre jueces (kappa), jueces frente a la revisión manual y BERTScore
├── colab/embed_corpus.py      Embeddings del corpus en GPU (Google Colab) para los índices
├── data/
│   ├── queries_es.jsonl       Las 34 consultas del Hito 1 traducidas a mano al español (mismos relevant_ids)
│   ├── qa_eval_raw.jsonl      36 preguntas respondibles generadas por qwen3:8b (sin revisar)
│   ├── qa_eval.jsonl          48 preguntas respondibles revisadas: 24 en inglés + las mismas 24 en español
│   ├── unanswerable.jsonl     16 preguntas cuya respuesta no está en la colección (8 EN + 8 ES)
│   ├── val_answerable_raw.jsonl  48 candidatas de validación generadas por qwen3:8b (sin revisar)
│   ├── val_answerable.jsonl   Validación: 32 respondibles revisadas (16 EN + 16 ES, otras recetas)
│   ├── val_unanswerable.jsonl Validación: 22 sin respuesta (8 fuera de dominio + 14 platos ausentes)
│   ├── judge_check.csv        Revisión humana de 15 respuestas (se rellena a mano; sin el veredicto del juez)
│   ├── judge_check_contexto.md  Pregunta, respuesta y fragmentos del contexto de esas 15, para revisarlas
│   └── judge_check*_v1.*      La revisión de la versión anterior del chatbot (14/15), conservada
├── results/                   Tabla de recuperación, traducciones guardadas, respuestas por pregunta
│   │                          (generation_*.jsonl), judge_sample.csv (la muestra con el veredicto del juez),
│   │                          judge_gemma2-9b.jsonl (segundo juez) y bertscore_xlmr.jsonl
│   └── validacion/            Resultados de cada configuración en validación
├── requirements_hito2.txt
└── MILESTONE_2.md
```

El código del Hito 1 (`Hito1/src`) se reutiliza tal cual: carga del corpus y de las consultas,
preprocesado con spaCy, TF-IDF, BM25 y la función `evaluate` (Recall@K y MRR@10).

## Reproducir los resultados

**1. Instalación** (Python 3.12 o 3.13):

```powershell
pip install -r ..\Hito1\requirements_hito1.txt -r requirements_hito2.txt
python -m spacy download en_core_web_sm
```

**2. Clave del servidor de LLMs de la UC3M** (generador, traducción y juez). No está en el
repositorio: se lee de la variable de entorno `UC3M_LLM_KEY`. Alternativa en local:
`ollama pull llama3.1:8b` y `GEN_URL = LOCAL_URL` en la §0 del notebook.

```powershell
$env:UC3M_LLM_KEY = "<clave del enunciado>"
```

**3. Construir el índice y lanzar la evaluación**: abrid `hito2_rag.ipynb` desde la carpeta
`Hito2` y ejecutad `Kernel > Restart & Run All`, o desde la terminal:

```powershell
cd Hito2
jupyter nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=10800 hito2_rag.ipynb
```

- **Índice** (sección 2): los embeddings de las 10.000 recetas (y de los fragmentos del experimento)
  se calculan una vez en GPU con `colab/embed_corpus.py` en Google Colab (T4, ~25 min) y se copian
  en `Hito2/index/cache/`; el notebook los carga en ChromaDB (`Hito2/index/`, no se versiona). Si
  no están, los calcula en CPU (~30 min con `multilingual-e5-base` y ~90 min con `bge-m3` por
  índice, reanudable).
- **Recuperación** (sección 3, ~15 min en CPU): tabla única con baseline, densa, fragmentación,
  híbrida y re-ranking; receta fuente en el contexto en `qa_eval`; test de McNemar.
- **Validación** (sección 4.2): se carga de `results/validacion/`; `python -m rag.validation`
  la repite (~1 h en el servidor UC3M).
- **Evaluación de la generación** (sección 5): se carga de `results/generation_*.jsonl`; con
  `RUN_GENERATION_EVAL = True` se repite (~15–25 min con el generador y el juez `qwen3:8b` en el
  servidor UC3M). Con `RUN_JUDGE = False` se omiten las métricas del juez. El servidor es
  compartido: no lancéis la evaluación completa en las horas previas a la entrega.
- **Comprobación del juez** (sección 5.2): leyendo `data/judge_check_contexto.md` (pregunta,
  respuesta y los 5 fragmentos que tenía el LLM), se rellenan a mano en `data/judge_check.csv` las
  columnas `humano_fiel` y `humano_relevante` (si/no), `revisor` y, si se quiere, `comentario`.
  El CSV usa `;` y se abre bien con Excel. Para no dejarse influir, el veredicto del juez no está
  ahí, sino en `results/judge_sample.csv`. Después basta con ejecutar la configuración (§0) y la
  celda de la §5.2, sin repetir la evaluación: cuenta en cuántos casos coinciden y cuáles discrepan.

## Conjuntos de evaluación de la generación

**Preguntas respondibles (`qa_eval.jsonl`).** `qwen3:8b` generó una pregunta y su respuesta de
referencia para 36 recetas elegidas al azar (semilla 2026), excluyendo las 34 del Hito 1 y
rotando el tipo de pregunta: ingrediente, cantidad, temperatura, tiempo, técnica y forma de
servir o conservar. Revisión manual de las 36, leyendo cada una junto a su receta:

- **Descartadas (12)**: la referencia no estaba en la receta o era inventada (qa06 *servir con
  canela*, qa21 *tostar los anacardos*, qa24 *cómo conservar el bizcocho*, qa25 *tipo de
  patata*, qa31 *cilantro fresco*, qa32 *½ taza de cheddar*), la pregunta no tenía sentido
  (qa10 *cuánto se tarda en cortar la piña*) o la respuesta era "la receta no lo dice"
  (qa08, qa15, qa19, qa27, qa33).
- **Corregidas (2)**: qa07 (la referencia era solo *"stir in the sour cream"*; ahora describe la
  salsa completa) y qa20 (cantidad de asiago).
- **Traducidas al español (24)**: las 24 que quedan, con el mismo estilo y revisadas a mano (la
  traducción automática de `qwen3:8b` cambiaba nombres de platos e ingredientes, p. ej.
  *grouper* → *lubina*). Así las 24 preguntas están en los dos idiomas (misma receta y misma
  referencia) y la diferencia entre idiomas se mide pregunta a pregunta.

**Conjunto de validación (`val_answerable.jsonl`, `val_unanswerable.jsonl`).** Para elegir k, el
prompt y el umbral sin tocar los conjuntos de evaluación: 48 preguntas generadas con `qwen3:8b`
sobre recetas que no están ni en las 34 consultas del Hito 1 ni en `qa_eval`, de las que quedan 32
tras la revisión manual (16 en inglés y 16 en español, de recetas distintas), y 22 preguntas sin
respuesta (8 fuera de dominio y 14 platos que no aparecen en ninguna receta).

**Preguntas sin respuesta en la colección (`unanswerable.jsonl`).** 16 preguntas escritas a mano,
8 en inglés y 8 en español: 8 fuera de dominio (pasaporte, Mundial 2010, renta, DNI…) y 8 sobre
platos o técnicas que hemos comprobado que **no** aparecen en el texto de ninguna receta
(*bibimbap*, *sous vide*, *beef Wellington*, *bubble tea*, *cocido madrileño*, *salmorejo*,
*churros*, *horchata*).

**Consultas en español (`queries_es.jsonl`).** Traducción a mano de las 34 consultas del Hito 1,
con los mismos `relevant_ids`, para medir la recuperación con preguntas en español.
