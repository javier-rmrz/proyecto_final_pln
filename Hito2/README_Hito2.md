# Hito 2 — Sistema RAG sobre recetas (Food.com)

Chatbot RAG (aplicación A del enunciado) sobre la misma colección, la misma unidad de indexación
(cada receta es un único fragmento `<doc_id>_c00`) y las mismas consultas (`Hito1/data/queries.jsonl`)
que el baseline del Hito 1. Recuperación densa con el modelo de embeddings **multilingüe**
`BAAI/bge-m3` en **ChromaDB** (coseno), traduciendo antes al inglés las preguntas en otro idioma,
y generación con un LLM de pesos abiertos (`llama3.1:8b`, temperatura 0) que
cita los fragmentos, dice "No lo sé" cuando el contexto no tiene la respuesta y responde en el
idioma de la pregunta. Resultados y decisiones en `MILESTONE_2.md`.

## Estructura

```
Hito2/
├── hito2_rag.ipynb            Notebook principal (ejecutado, con salidas)
├── rag/
│   ├── chunking.py            Unidad de indexación: receta completa, `<doc_id>_c00`
│   ├── dense.py               Sentence embeddings (prefijos por modelo) + ChromaDB
│   ├── hybrid.py              Búsqueda híbrida (RRF de BM25 + denso) y re-ranking (cross-encoder)
│   ├── llm.py                 Cliente de la API de Ollama (local o servidor UC3M; clave en UC3M_LLM_KEY)
│   ├── chatbot.py             Chatbot RAG: prompt, umbral de relevancia, citas, idioma
│   └── eval_generation.py     Generación de preguntas, jueces LLM y métricas por requisito
├── data/
│   ├── queries_es.jsonl       Las 34 consultas del Hito 1 traducidas a mano al español (mismos relevant_ids)
│   ├── qa_eval_raw.jsonl      36 preguntas respondibles generadas por qwen3:8b (sin revisar)
│   ├── qa_eval.jsonl          36 preguntas respondibles revisadas: 24 en inglés + 12 en español
│   ├── unanswerable.jsonl     16 preguntas cuya respuesta no está en la colección (8 EN + 8 ES)
│   ├── judge_check.csv        Revisión humana de 15 respuestas (se rellena a mano; sin el veredicto del juez)
│   └── judge_check_contexto.md  Pregunta, respuesta y fragmentos del contexto de esas 15, para revisarlas
├── results/                   Lo que escribe el notebook: tabla de recuperación, respuestas por
│                              pregunta y judge_sample.csv (la muestra con el veredicto del juez)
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
ollama pull llama3.1:8b
```

**2. Clave del servidor de LLMs de la UC3M** (para el juez de la evaluación). No está en el
repositorio: se lee de la variable de entorno `UC3M_LLM_KEY`.

```powershell
$env:UC3M_LLM_KEY = "<clave del enunciado>"
```

**3. Construir el índice y lanzar la evaluación**: abrid `hito2_rag.ipynb` desde la carpeta
`Hito2` y ejecutad `Kernel > Restart & Run All`, o desde la terminal:

```powershell
cd Hito2
jupyter nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=10800 hito2_rag.ipynb
```

- **Índice** (sección 2): la primera vez calcula los embeddings de las 10.000 recetas con los dos
  modelos y los guarda en `Hito2/index/` (ChromaDB, no se versiona). En CPU tarda ~30 min con
  `multilingual-e5-base` y ~90 min con `bge-m3`; las siguientes ejecuciones lo reutilizan.
- **Recuperación** (sección 3): tabla única con baseline, densa, híbrida y re-ranking.
- **Evaluación de la generación** (sección 5): ~15 min con `llama3.1:8b` en GPU local y el juez
  `qwen3:8b` en el servidor UC3M. Con `RUN_JUDGE = False` se omiten las métricas del juez. El
  servidor es compartido: no lancéis la evaluación completa en las horas previas a la entrega.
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
- **Traducidas al español (12)**: qa01, qa02, qa04, qa05, qa09, qa12, qa14, qa16, qa22, qa23,
  qa26 y qa34, traducidas a mano (la traducción automática de `qwen3:8b` cambiaba nombres de
  platos e ingredientes, p. ej. *grouper* → *lubina*).

**Preguntas sin respuesta en la colección (`unanswerable.jsonl`).** 16 preguntas escritas a mano,
8 en inglés y 8 en español: 8 fuera de dominio (pasaporte, Mundial 2010, renta, DNI…) y 8 sobre
platos o técnicas que hemos comprobado que **no** aparecen en el texto de ninguna receta
(*bibimbap*, *sous vide*, *beef Wellington*, *bubble tea*, *cocido madrileño*, *salmorejo*,
*churros*, *horchata*).

**Consultas en español (`queries_es.jsonl`).** Traducción a mano de las 34 consultas del Hito 1,
con los mismos `relevant_ids`, para medir la recuperación con preguntas en español.
