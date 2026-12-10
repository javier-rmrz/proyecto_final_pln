# MILESTONE 2 — Sistema RAG

**Grupo:** Samuel Ruiz Valera, Javier Ramírez Zarzoso, Jorge Sabariego Martos, Alejandro Martín Martínez · **Aplicación:** A. Chatbot sobre base de datos documental
**Repositorio:** https://github.com/javier-rmrz/proyecto_final_pln · **Commit del hito:** ⟨hash del commit entregado, tras fusionar en `main`⟩

Misma colección (10.000 recetas de Food.com), misma unidad de indexación (cada receta es un único
fragmento `<doc_id>_c00`) y mismas consultas (`Hito1/data/queries.jsonl`) que el Hito 1, evaluadas con
el mismo procedimiento a nivel de documento. Todo está en `Hito2/hito2_rag.ipynb` (ejecutado, con salidas).

## Decisiones
| Componente | Elección y motivo |
|---|---|
| Embeddings | **`BAAI/bge-m3`** (multilingüe). Longitud máxima 8.192 tokens; las recetas tienen 183 tokens de mediana, 637 en el p99 y 1.547 como máximo, así que se trunca el **0 %**. Se comparó con `intfloat/multilingual-e5-base` (máx. 512, trunca el 2,6 %), que recupera peor. |
| Unidad de indexación | La **receta completa** (como en el Hito 1). Fragmentar en trozos de ~200 o ~100 palabras no mejora (ver tabla). |
| Consultas en otro idioma | Se **traducen al inglés** con el LLM solo para buscar: con `bge-m3` solo, la recuperación en español cae a Recall@10 0,35; traduciendo sube a 0,76 (McNemar p = 0,0001). |
| Base vectorial | ChromaDB persistente, similitud del coseno (HNSW). |
| Re-ranking / fusión | **Re-ranking**: un cross-encoder (`ms-marco-MiniLM-L-6-v2`) reordena los 30 primeros de `bge-m3`. Es lo mejor en los dos idiomas y pone la receta fuente en el contexto en 48/48 preguntas (44/48 sin él), a cambio de ~1–2 s por consulta en CPU. La **fusión RRF con BM25 empeora** (también con la consulta traducida) y no se usa. |
| k | **5** recetas en el contexto (cada una hasta 1.000 palabras; contexto del LLM de 6.144 tokens). |
| LLM | **`llama3.1:8b`** (pesos abiertos) en el servidor UC3M (API de Ollama), **temperatura 0**, top-p 0,9, semilla fija. Un único generador: no comparamos otros por tiempo y cómputo. |
| Prompt | Fragmentos con su id (`[recipe_123_c00]`); responder **solo** con el contexto; **citar** los fragmentos usados; si el contexto no tiene la respuesta, decir exactamente *"No lo sé: las recetas disponibles no contienen esa información."* (en el idioma de la pregunta); responder en el idioma de la pregunta, detectado con `lingua`, traduciendo lo que se toma de las recetas. Las fuentes se listan con su título y el enlace a Food.com. |
| "No lo sé" sin LLM | Si la similitud coseno del mejor fragmento (`bge-m3`) no llega a **0,579**, se responde "no lo sé" sin llamar al LLM. Umbral = menor coseno de las preguntas con respuesta conocida que no son de evaluación (68 consultas del Hito 1 + 32 de validación) − 0,01. |

**NOTA: k, prompt y umbral se eligieron con un conjunto de validación** distinto del de evaluación (32 preguntas
respondibles y 22 sin respuesta, sobre otras recetas; `Hito2/data/val_*.jsonl`, notebook §4.2):

| Configuración (validación) | Corrección | Fidelidad | "No lo sé" sin respuesta | Generación |
|---|:-:|:-:|:-:|:-:|
| k = 3 | 0,81 | 0,98 | 21/22 | 3,3 s |
| **k = 5 (elegida)** | **0,83** | 0,97 | 20/22 | 5,3 s |
| k = 10 | 0,83 | 0,94 | 22/22 | 7,7 s |
| k = 5, evidencia literal antes de responder | 0,83 | 0,81 | 20/22 (17/22 sin umbral) | — |
| k = 5, responder en inglés y traducir | 0,81 | 0,93 | 22/22 | — |

Ninguna diferencia de corrección es significativa (bootstrap pareado). La evidencia literal deja respuestas
telegráficas y contesta más preguntas sin respuesta; responder en inglés y traducir no mejora el español y cita
menos la receta fuente. Sin umbral, el LLM ya dice "no lo sé" en 20/22: el umbral solo ahorra la llamada al LLM
en las más alejadas, sin bloquear ninguna respondible de validación.

## Recuperación frente al baseline (34 consultas, a nivel de documento)
| Variante | R@5 en | R@10 en | MRR@10 en | R@10 es | R@5 es→en | R@10 es→en | MRR@10 es→en |
|---|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| TF-IDF + coseno (Hito 1) | 0,53 | 0,53 | 0,42 | 0,00 | 0,47 | 0,50 | 0,34 |
| BM25 (Hito 1) | 0,53 | 0,59 | 0,39 | 0,00 | 0,44 | 0,56 | 0,38 |
| Densa `multilingual-e5-base` | 0,59 | 0,76 | 0,53 | 0,21 | 0,56 | 0,68 | 0,42 |
| Densa `bge-m3` | 0,71 | 0,76 | 0,56 | 0,35 | 0,62 | 0,76 | 0,52 |
| `bge-m3`, fragmentos de ~200 palabras | 0,68 | 0,76 | 0,54 | 0,35 | 0,62 | 0,76 | 0,54 |
| `bge-m3`, fragmentos de ~100 palabras | 0,71 | 0,79 | 0,62 | 0,35 | 0,65 | 0,71 | 0,45 |
| Híbrida RRF: BM25 + `bge-m3` | 0,65 | 0,71 | 0,51 | 0,35 | 0,59 | 0,68 | 0,49 |
| **`bge-m3` + re-ranking (top-30)** (elegida) | **0,79** | **0,88** | **0,63** | 0,29 | **0,74** | **0,88** | **0,57** |
| `bge-m3` + re-ranking (top-15) | 0,71 | 0,82 | 0,58 | 0,35 | 0,65 | 0,74 | 0,52 |

`en`: las consultas de `queries.jsonl`; `es`: las mismas traducidas a mano al español (`Hito2/data/queries_es.jsonl`);
`es→en`: esas consultas en español traducidas al inglés por el LLM, como hace el chatbot. Con 34 consultas,
ninguna diferencia entre `bge-m3` y sus variantes es significativa (McNemar, notebook §3.3); el re-ranking
gana 4 consultas en cada idioma y no pierde ninguna pregunta de `qa_eval`.

## Evaluación de cada requisito funcional
Conjuntos (`Hito2/data/`): **48 preguntas respondibles** con referencia (`qa_eval.jsonl`: 24 en inglés generadas
con `qwen3:8b` y revisadas a mano, y las mismas 24 traducidas al español, pareadas) y **16 preguntas cuya
respuesta no está en la colección** (`unanswerable.jsonl`: 8 fuera de dominio y 8 platos que no aparecen en
ninguna receta; 8 EN + 8 ES). Entre corchetes, intervalos de confianza del 95 % por bootstrap.

| Requisito | Prueba | Resultado |
|---|---|---|
| Citar los documentos | 48 respondibles; comprobación automática | **100 %** de las respuestas citan solo fragmentos recuperados; el **92 %** cita la receta fuente (EN 100 %, ES 83 %). **Cobertura documental**: 46/48 respondidas con cita a la base |
| No responder sin información | 16 sin respuesta | Dice "no lo sé" en **16/16** (12 por el umbral). Abstenciones indebidas: **2/48** (qa16_es por el umbral; qa36_es por el LLM) |
| Mismo idioma | las 64 preguntas | 58/64 según `lingua`; **61/64** tras revisarlas (3 errores del detector en respuestas cortas en español; 3 respuestas mezclan inglés: qa04_es, qa09_es, qa28_es) |
| Fidelidad y relevancia | 46 respuestas; juez `qwen3:8b` (UC3M, otra familia que el generador); segundo juez `gemma2:9b` y BERTScore en §5.4 | Fidelidad **0,97** [0,92; 1,00] (2 respuestas con una afirmación que contradice la receta) · relevancia **98 %** · corrección frente a la referencia **0,81** [0,71; 0,91] (EN 0,875, ES 0,75; diferencia +0,125, p = 0,22). **Comprobación manual** de 15 respuestas: coincidimos con el juez en **12/15 en fidelidad** y **13/15 en relevancia**. El juez da por buenas las 15: es indulgente, y en la muestra la fidelidad humana es **0,80** |
| Tiempo de respuesta | las 64 preguntas | **5,7 s** de media (p50 2,8 s, p90 11,6 s): 2,3 s en inglés y 9,2 s en español (traducción 4,8 s + generación 4,9 s, en el servidor compartido) |


## Ejemplos y análisis de errores
- *"¿Cuánto tiempo hay que dejar los nuggets de mero en la nevera con el suero de mantequilla y la salsa picante?"* → *"…durante 30-60 minutos [recipe_102693_c00]"* (en la versión anterior se perdía al traducir *mero*).
- *"How long does it take to cook the polenta until it thickens…?"* → *"It takes about 30 minutes [recipe_186142_c00]"*: antes la receta no entraba en el top-5 entre decenas de polentas; el re-ranking la pone primera.
- *"¿Cómo se hace un cocido madrileño tradicional?"* → *"No lo sé: las recetas disponibles no contienen esa información."* (por el umbral, sin llamar al LLM).
- **Recuperación: 0** de los 12 fallos (antes 3 de 11).
- **Generación: 11**. Con la receta en el contexto, el modelo de 8B la lee mal: *"No, it does not"* a si la sopa de patata lleva queso, cuando lleva cheddar (qa01); con varias recetas de pavo en el contexto toma los tiempos de otra (qa23, qa23_es, qa34_es); no relaciona *lenguado* con *sole* y dice que no lo sabe (qa36_es); añade un detalle que contradice la receta (qa17_es, qa30_es); o deja fuera parte de la respuesta (qa13, qa34, qa07_es, qa35_es).
- **Umbral: 1**. qa16_es tiene la receta en el contexto, pero su coseno (0,550) no llega a 0,579.
- **Juez indulgente**: el prompt de fidelidad distingue ahora las afirmaciones que contradicen la receta de las que no aparecen y detecta 2, pero en la revisión manual todos los desacuerdos van en la misma dirección. Da por fieles qa18 (mezcla dos pasos de la receta), qa23_es (junta el tiempo de una receta de pavo con la temperatura de otra y traduce 1 ¾ h como "1 hora y cuarto") y qa34_es (responde con la receta de costra de avellanas y limón, 1 h, en lugar de la de hierbas, 30 min): cada dato está en algún fragmento del contexto, y el juez no comprueba que salga de la receta por la que se pregunta. Da por relevantes qa09 (copia la frase de la receta sin responder sí o no) y qa13 (solo el romero fresco; la receta lleva fresco y seco). Tampoco marca qa01 como contradicción. La fidelidad de 0,97 es, por tanto, una cota optimista (0,80 en la muestra revisada). La revisión de la versión anterior (14/15) se conserva en `Hito2/data/judge_check_v1.csv`.
- **Segundo juez y BERTScore** (notebook §5.4), sobre las mismas respuestas sin regenerarlas. `gemma2:9b` (otra familia, en UC3M) da una corrección de **0,79** [0,70; 0,88] frente a 0,81 de `qwen3:8b` (diferencia −0,02, p = 0,53; acuerdo 42/46 en correcta o no, κ = 0,78; en las 6 discrepancias `gemma2:9b` da "parcial"), y la diferencia EN − ES sigue sin ser significativa (+0,08, p = 0,32): el sesgo de que `qwen3:8b` escribiera las referencias no parece inflar la corrección. Pero frente a la revisión manual tiene **el mismo punto ciego**: 15/15 fieles y relevantes y los mismos 5 desacuerdos. El fallo está en el juicio de fidelidad (cada afirmación se compara con todo el contexto), no en el modelo; para el proyecto final, comprobar que cada dato sale de la receta por la que se pregunta. **BERTScore** (`xlm-roberta-large`, reescalado) va en la misma dirección que el juez en inglés (0,71 en las correctas frente a 0,27–0,29 en las parciales e incorrectas; Spearman 0,49, p = 0,014), pero no separa una respuesta corta correcta ("2 slices", qa26) de una incorrecta, y frente a referencias en inglés no sirve en español (0,12 de media frente a 0,64).

## Cómo reproducir los resultados
1. `pip install -r Hito1/requirements_hito1.txt -r Hito2/requirements_hito2.txt` y `python -m spacy download en_core_web_sm`.
2. Clave del servidor UC3M en el entorno (no está en el repositorio): `$env:UC3M_LLM_KEY = "<clave>"`. El generador, la traducción y el juez se ejecutan allí (alternativa local: `ollama pull llama3.1:8b` y `GEN_URL = LOCAL_URL` en la §0).
3. **Índice** (opcional, en GPU): `python Hito2/colab/embed_corpus.py --corpus Hito1/data/corpus_foodcom.jsonl --out <dir>` en Google Colab (T4, ~25 min) y copiar los `.npy`/`.jsonl` en `Hito2/index/cache/`; el notebook los carga en ChromaDB. Sin ellos, la §2 calcula los embeddings en CPU (~90 min con `bge-m3`, reanudable).
4. **Notebook**: desde `Hito2/`, `jupyter nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=10800 hito2_rag.ipynb`. La §3 calcula la tabla de recuperación (~15 min en CPU). La validación (§4.2) y la evaluación (§5) se cargan de `Hito2/results/validacion/` y `Hito2/results/generation_*.jsonl`; para repetirlas, `python -m rag.validation` (~1 h) y `RUN_GENERATION_EVAL = True` (~15–25 min) en el servidor UC3M.
5. **Segundo juez y BERTScore** (§5.4): `python -m rag.rejudge --model gemma2:9b --url https://yiyuan.tsc.uc3m.es --key-env UC3M_LLM_KEY` (~5 min) y `python -m rag.judge_compare` (BERTScore en CPU, ~3 min; descarga `xlm-roberta-large`, ~2 GB); el notebook carga los dos resultados.
6. **Comprobación del juez**: con `data/judge_check_contexto.md` delante, rellenar `humano_fiel` y `humano_relevante` (si/no) en `data/judge_check.csv` y ejecutar la §0 y la §5.2 del notebook.

## Uso de herramientas de IA generativa
- **En el sistema**: `llama3.1:8b` (traducción de consultas y generación), `qwen3:8b` (generación de preguntas de evaluación y de validación, y juez) y `gemma2:9b` (segundo juez).
- **Asistente de código**: Se ha utilizado el modelo Claude Opus 5.5 como apoyo en el desarrollo del hito 2 en el notebook, así como para realizar los experimentos y las traducciones al español (revisadas por el grupo). También se ha utilizado claude para corregir textos y dar formato al presente documento.
