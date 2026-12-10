# MILESTONE 2 — Sistema RAG

**Grupo:** Samuel Ruiz Valera, Javier Ramírez Zarzoso, Jorge Sabariego Martos, Alejandro Martín Martínez · **Aplicación:** A. Chatbot sobre base de datos documental
**Repositorio:** https://github.com/javier-rmrz/proyecto_final_pln · **Commit del hito:** ⟨hash del commit entregado, tras fusionar en `main`⟩

Misma colección (10.000 recetas de Food.com), misma unidad de indexación (cada receta es un único
fragmento `<doc_id>_c00`) y mismas consultas (`Hito1/data/queries.jsonl`) que el Hito 1, evaluadas con
el mismo procedimiento a nivel de documento. Todo está en `Hito2/hito2_rag.ipynb` (ejecutado).

## Decisiones
| Componente | Elección y motivo |
|---|---|
| Embeddings | **`BAAI/bge-m3`** (multilingüe). Longitud máxima 8.192 tokens; las recetas tienen 183 tokens de mediana, 637 en el p99 y 1.547 como máximo, así que se trunca el **0 %**. Se comparó con `intfloat/multilingual-e5-base` (máx. 512, trunca el 2,6 %), que recupera peor. |
| Consultas en otro idioma | Se **traducen al inglés** con el LLM solo para buscar: con `bge-m3` solo, la recuperación en español cae a Recall@10 0,35; traduciendo sube a 0,76 (0,71 traduciendo con otro modelo, ver *Sesgos*). |
| Base vectorial | ChromaDB persistente, similitud del coseno (HNSW). |
| k | 5 fragmentos en el contexto. Cada receta se pasa entera salvo las de más de 350 palabras, que se cortan (el 2,1 % del corpus; ninguna receta fuente de la evaluación). Contexto del LLM: 6.144 tokens. |
| Fusión / re-ranking | La fusión RRF con BM25 **empeora**, también con la consulta traducida. El **re-ranking** con cross-encoder **sobre la consulta traducida** es la mejor variante en los dos idiomas (R@10 0,88 en inglés y en español) y en GPU cuesta ~0,1 s por consulta. **No se usa en el chatbot evaluado**: las respuestas y la revisión manual del juez se hicieron sin él, y cambiarlo obliga a repetir ambas. Queda para el proyecto final. |
| LLM | **`llama3.1:8b`** (Ollama local; el mismo modelo está en el servidor UC3M), **temperatura 0**, top-p 0,9, semilla fija. |
| Prompt | Fragmentos con su id (`[recipe_123_c00]`); responder **solo** con el contexto; **citar** los fragmentos usados; si el contexto no tiene la respuesta, decir exactamente *"No lo sé: las recetas disponibles no contienen esa información."*; responder en el idioma de la pregunta (traduciendo lo que se toma de las recetas). |
| "No lo sé" sin LLM | Si la similitud coseno del mejor fragmento es menor que un umbral (0,579, calibrado con las 68 consultas del Hito 1, que no se usan en la evaluación), se responde "no lo sé" sin llamar al LLM. |

## Recuperación frente al baseline (34 consultas, a nivel de documento)
| Variante | R@5 en | R@10 en | MRR@10 en | R@5 es | R@10 es | MRR@10 es |
|---|:-:|:-:|:-:|:-:|:-:|:-:|
| TF-IDF + coseno (Hito 1) | 0,53 | 0,53 | 0,42 | 0,00 | 0,00 | 0,00 |
| BM25 (Hito 1) | 0,53 | 0,59 | 0,39 | 0,00 | 0,00 | 0,00 |
| Densa `multilingual-e5-base` | 0,59 | 0,76 | 0,53 | 0,18 | 0,21 | 0,13 |
| Densa `bge-m3` | 0,71 | 0,76 | 0,56 | 0,32 | 0,35 | 0,23 |
| Híbrida RRF: BM25 + `bge-m3` | 0,65 | 0,71 | 0,51 | 0,21 | 0,35 | 0,10 |
| `bge-m3` + re-ranking (cross-encoder) | **0,79** | **0,88** | **0,63** | 0,18 | 0,29 | 0,10 |
| **`bge-m3` + traducción de la consulta** (elegida) | 0,71 | 0,76 | 0,56 | 0,62 | 0,76 | 0,52 |
| Híbrida RRF + traducción | 0,65 | 0,71 | 0,51 | 0,59 | 0,68 | 0,49 |
| `bge-m3` + traducción + re-ranking (30 candidatos) | **0,79** | **0,88** | **0,63** | **0,74** | **0,88** | **0,57** |
| `bge-m3` + traducción + re-ranking (15 candidatos) | 0,71 | 0,82 | 0,58 | 0,65 | 0,74 | 0,52 |
| `bge-m3` + traducción con `gemma2:9b` | 0,71 | 0,76 | 0,56 | 0,62 | 0,71 | 0,50 |

`en`: las consultas de `queries.jsonl`; `es`: las mismas traducidas a mano al español
(`Hito2/data/queries_es.jsonl`). El cross-encoder (`ms-marco-MiniLM-L-6-v2`) solo sabe inglés: por eso
empeora con la consulta en español y es el mejor con la consulta traducida. El índice se calculó en GPU:
TF-IDF, BM25, `bge-m3` y la traducción dan exactamente lo mismo que en CPU; en `multilingual-e5-base` en
español y en las híbridas cambian una o dos consultas por diferencias numéricas.

## Evaluación de cada requisito funcional
Conjuntos (`Hito2/data/`): 36 preguntas respondibles con referencia (24 EN + 12 ES; generadas con `qwen3:8b`
y revisadas a mano) y 16 preguntas cuya respuesta no está en la colección (8 EN + 8 ES).

| Requisito | Prueba | Resultado |
|---|---|---|
| Citar los documentos | 36 respondibles; comprobación automática | **100 %** de las respuestas citan solo fragmentos recuperados; el 86 % cita la receta fuente |
| Cobertura documental | 36 respondibles | **94 %** (34/36) contestadas con al menos una cita a la base |
| No responder sin información | 16 sin respuesta | Dice "no lo sé" en **16/16** (12 por el umbral; 15/16 con la frase exacta: en ood15 el LLM lo dice con otras palabras). Abstenciones indebidas: 2/36, **las dos por el umbral** |
| Mismo idioma | las 52 preguntas | 49/52 según `langdetect`; **50/52** tras revisarlas (un error del detector en una respuesta de 4 palabras). Solo las respuestas que escribe el LLM (sin las 12 frases fijas del umbral): 92 % según `langdetect` |
| Fidelidad y relevancia | 34 respuestas; juez `qwen3:8b` (UC3M) | Fidelidad 0,99 · relevancia 100 % · corrección 0,74 (EN 0,81, ES 0,58). **Comprobación manual** de 15 respuestas: coincidimos con el juez en **14/15 en fidelidad** (discrepa en qa09) y **15/15 en relevancia** |
| Tiempo de respuesta | las 52 preguntas | 4,9 s de media (p90 7,7 s); 4,3 s EN y 5,8 s ES |

Intervalos de confianza (bootstrap, 10.000 remuestreos, IC del 95 %). Con 36 preguntas son amplios:
corrección EN 0,81 [0,65–0,96] y ES 0,58 [0,33–0,83]; receta fuente en el contexto 0,89 [0,78–0,97].
La diferencia entre idiomas es orientativa.

## Sesgos y cómo se han comprobado
En dos sitios el mismo LLM hace dos papeles. Para ver si eso infla los resultados, hemos repetido
esas partes con `gemma2:9b` (servidor UC3M, otra familia), sin regenerar las respuestas:

- Juez. `qwen3:8b` escribió las preguntas y sus referencias y además juzga la corrección. Con
  `gemma2:9b` como segundo juez sobre las mismas 34 respuestas:
  - Corrección 0,78 frente a 0,74: `qwen3:8b` no se favorece, es incluso algo más estricto.
  - Mismo veredicto de corrección en 23/34, de relevancia en 34/34 y de fidelidad en 32/34.
  - En español la corrección sube de 0,58 a 0,71, así que parte de la diferencia entre idiomas depende
    del juez.
  - `gemma2:9b` usa además un prompt que marca las afirmaciones que contradicen el contexto:
    - Detecta qa09 y qa09_es, que `qwen3:8b` daba por fieles.
    - No detecta qa01.
    - Marca por error qa23: los 165 °F están en la receta que cita.
  - Coincide con nuestra revisión manual en 14/15, y falla justo en qa23.
- Traducción. `llama3.1:8b` escribió las consultas del Hito 1 y también traduce al inglés su
  versión en español, así que podría recuperar sus propias palabras.
  - Traduciendo con `gemma2:9b`, el R@10 en español es 0,71 (frente a 0,76) y el MRR 0,50 (frente a
    0,52).
  - Las traducciones de `gemma2:9b` se parecen más a las consultas originales que las de Llama
    (Jaccard de palabras 0,67 frente a 0,61).
  - No hay indicio de que Llama se favorezca: la mejora por traducir (de 0,35 a 0,71–0,76) se mantiene
    con otro traductor.

## Ejemplos y análisis de errores
- ✅ *"How long should the grouper nuggets be refrigerated…?"* → *"30-60 minutes [recipe_102693_c00]"*.
- ✅ *"¿Cuántas lonchas de provolone se ponen en cada cuenco de sopa de cebolla francesa?"* → *"Se ponen 2 lonchas de queso provolone en cada cuenco [recipe_184677_c00]"*.
- ✅ *"¿Cómo se hace un cocido madrileño tradicional?"* → *"No lo sé: las recetas disponibles no contienen esa información."*

De las 11 respondibles que fallan (no son del todo correctas o se abstienen), **3 son de recuperación,
6 de generación y 2 del umbral**:

- ❌ **Recuperación** (qa16, qa23, qa23_es): la receta fuente no entra en las 5 primeras.
  - *"How long does it take to cook the polenta until it thickens…?"*: hay decenas de recetas de polenta,
    la buscada no entra y el modelo responde *"about 10 minutes"* con otra receta (bien citada).
  - Lo mismo pasa con *"asar el pavo"*.
  - Las dos preguntas nombran el plato de forma genérica ("the polenta", "the turkey"), así que en parte
    el problema es cómo están escritas.
- ❌ **Generación** (qa01, qa09, qa09_es, qa34, qa34_es, qa05_es): con la receta en el contexto, el modelo
  de 8B la lee mal.
  - *"No, the Creamy Potato Soup… does not include any type of cheese"* cuando la receta lleva cheddar
    (qa01).
  - *"no hay que esterilizar los tarros"* cuando la receta dice hervirlos (qa09 y qa09_es).
  - Deja fuera parte de la respuesta (qa34 y qa34_es) o añade un detalle que no está (qa05_es).
- ❌ **Umbral** (qa02_es, qa16_es): la similitud del mejor fragmento (0,557 y 0,550) no llega al umbral
  (0,579) y el sistema dice "no lo sé" **sin llamar al LLM**.
  - En qa16_es la receta fuente sí estaba entre las recuperadas.
  - Son las dos abstenciones indebidas: el coste de la barrera que bloquea las 8 preguntas fuera de
    dominio.
- ⚠️ **Juez**: en la revisión manual la única discrepancia es qa09, que el juez da por fiel aunque su
  conclusión ("no hay que esterilizar") contradice el fragmento que cita; fuera de la muestra le pasa lo
  mismo con qa01. El juez detecta bien lo que no está en el contexto, pero no las conclusiones que lo
  contradicen, así que la fidelidad de 0,99 es optimista. Las respuestas incompletas (qa05_es, qa16,
  qa23, qa35) las consideramos fieles: omiten datos, pero no inventan nada.

## Limitaciones conocidas
- Traducción sin limpiar en las respuestas guardadas. La salida del LLM se usaba tal cual para buscar:
  - En q18 la consulta llevaba delante *"Here is the translation:"*.
  - En ood06 (*"¿Qué tiempo va a hacer mañana en Madrid?"*) el modelo no tradujo, porque el prompt hablaba
    de "cooking question". Acabó en "no lo sé" por el umbral.
  - Ya está corregido en el código (`clean_translation` y un prompt nuevo). Limpiar q18 no cambia el
    Recall (fila "traducción limpia" del notebook).
- Detección de idioma. `langdetect` falla con textos cortos: ood09, en inglés, se detectó como
  indonesio y se tradujo sin necesidad, y la respuesta de qa02 sale como rumano.
- Pocas preguntas. Con 36 respondibles los intervalos son amplios. La corrección (frente a la
  referencia) no se ha revisado a mano: solo la fidelidad y la relevancia.

## Cómo reproducir los resultados
1. `pip install -r Hito1/requirements_hito1.txt -r Hito2/requirements_hito2.txt` y
   `python -m spacy download en_core_web_sm`. Con GPU NVIDIA, instalar antes PyTorch con CUDA.
2. Clave del servidor UC3M en el entorno (no está en el repositorio): `$env:UC3M_LLM_KEY = "<clave>"`.
3. Índice y evaluación: desde `Hito2/`,
   `jupyter nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=10800 hito2_rag.ipynb`.
   - La sección 2 construye el índice (ChromaDB, no se versiona; en `Hito2/index/` o en `PLN_INDEX_DIR`).
     En una GPU RTX 3060 de 6 GB tarda ~4 min con `bge-m3` (con `$env:EMB_BATCH = "4"`); en CPU,
     ~30 min con `multilingual-e5-base` y ~90 min con `bge-m3`. Es reanudable si se corta.
   - La sección 3 calcula la tabla de recuperación.
   - Por defecto (`RUN_GENERATION = False`) la sección 5 carga las respuestas guardadas en
     `Hito2/results/` en lugar de regenerarlas, y el segundo juez y el traductor alternativo
     (`gemma2:9b`) guardan su salida y no se repiten. Así, con el índice hecho, el notebook entero tarda
     ~10 min.
   - Con `RUN_GENERATION = True` se vuelve a generar todo con `llama3.1:8b` (Ollama:
     `ollama pull llama3.1:8b`); la evaluación tardó 7,5 min en GPU.
4. Comprobación del juez: con `data/judge_check_contexto.md` delante, rellenar `humano_fiel` y
   `humano_relevante` (si/no) en `data/judge_check.csv` y ejecutar la §0 y la §5.2 del notebook, que cruza
   la revisión con el veredicto del juez (`results/judge_sample.csv`).

## Uso de herramientas de IA generativa
- **En el sistema**: `llama3.1:8b` (traducción de consultas y generación), `qwen3:8b` (generación de
  preguntas de evaluación y juez) y `gemma2:9b` (segundo juez y traductor alternativo, para medir los
  sesgos).
- **Asistente de código**: Claude Code (Claude Opus 5.5) para implementar los módulos de `Hito2/rag`, el
  notebook y los experimentos, proponer la revisión del conjunto de preguntas y las traducciones al
  español, revisar el código frente al enunciado (categoría de error "umbral", limpieza de la traducción,
  pruebas de sesgo e intervalos de confianza) y redactar `README_Hito2.md` y este documento.
