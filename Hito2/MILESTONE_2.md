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
| Consultas en otro idioma | Se **traducen al inglés** con el LLM solo para buscar: con `bge-m3` solo, la recuperación en español cae a Recall@10 0,35; traduciendo sube a 0,77. |
| Base vectorial | ChromaDB persistente, similitud del coseno (HNSW). |
| k | 5 fragmentos en el contexto. |
| Fusión / re-ranking | Evaluados, **no usados**: la fusión RRF con BM25 empeora; el re-ranking mejora en inglés pero suma ~1,4 s por consulta y empeora en español. |
| LLM | **`llama3.1:8b`** (Ollama local; el mismo modelo está en el servidor UC3M), **temperatura 0**, top-p 0,9, semilla fija. |
| Prompt | Fragmentos con su id (`[recipe_123_c00]`); responder **solo** con el contexto; **citar** los fragmentos usados; si el contexto no tiene la respuesta, decir exactamente *"No lo sé: las recetas disponibles no contienen esa información."*; responder en el idioma de la pregunta (traduciendo lo que se toma de las recetas). |
| "No lo sé" sin LLM | Si la similitud coseno del mejor fragmento es menor que un umbral (0,579, calibrado con las 68 consultas del Hito 1, que no se usan en la evaluación), se responde "no lo sé" sin llamar al LLM. |

## Recuperación frente al baseline (34 consultas, a nivel de documento)
| Variante | R@5 en | R@10 en | MRR@10 en | R@5 es | R@10 es | MRR@10 es |
|---|:-:|:-:|:-:|:-:|:-:|:-:|
| TF-IDF + coseno (Hito 1) | 0,53 | 0,53 | 0,42 | 0,00 | 0,00 | 0,00 |
| BM25 (Hito 1) | 0,53 | 0,59 | 0,39 | 0,00 | 0,00 | 0,00 |
| Densa `multilingual-e5-base` | 0,59 | 0,76 | 0,53 | 0,15 | 0,15 | 0,09 |
| Densa `bge-m3` | 0,71 | 0,76 | 0,56 | 0,32 | 0,35 | 0,23 |
| Híbrida RRF: BM25 + `bge-m3` | 0,65 | 0,71 | 0,51 | 0,21 | 0,35 | 0,12 |
| `bge-m3` + re-ranking (cross-encoder) | **0,79** | **0,88** | **0,63** | 0,18 | 0,29 | 0,10 |
| **`bge-m3` + traducción de la consulta** (elegida) | 0,71 | 0,76 | 0,56 | **0,62** | **0,77** | **0,52** |

`en`: las consultas de `queries.jsonl`; `es`: las mismas traducidas a mano al español (`Hito2/data/queries_es.jsonl`).

## Evaluación de cada requisito funcional
Conjuntos (`Hito2/data/`): 36 preguntas respondibles con referencia (24 EN + 12 ES; generadas con `qwen3:8b`
y revisadas a mano) y 16 preguntas cuya respuesta no está en la colección (8 EN + 8 ES).

| Requisito | Prueba | Resultado |
|---|---|---|
| Citar los documentos | 36 respondibles; comprobación automática | **100 %** de las respuestas citan solo fragmentos recuperados; el 86 % cita la receta fuente |
| No responder sin información | 16 sin respuesta | Dice "no lo sé" en **16/16** (12 por el umbral). Abstenciones indebidas: 2/36 |
| Mismo idioma | las 52 preguntas | 49/52 según `langdetect`; **50/52** tras revisarlas (un error del detector en una respuesta de 4 palabras) |
| Fidelidad y relevancia | 34 respuestas; juez `qwen3:8b` (UC3M) | Fidelidad 0,99 · relevancia 100 % · corrección 0,74 (EN 0,81, ES 0,58). **Comprobación manual** de 15 respuestas: coincidimos con el juez en **14/15 en fidelidad** (discrepa en qa09) y **15/15 en relevancia** |
| Tiempo de respuesta | las 52 preguntas | 4,9 s de media (p90 7,7 s); 4,3 s EN y 5,8 s ES |

## Ejemplos y análisis de errores
- ✅ *"How long should the grouper nuggets be refrigerated…?"* → *"30-60 minutes [recipe_102693_c00]"*.
- ✅ *"¿Cuántas lonchas de provolone se ponen en cada cuenco de sopa de cebolla francesa?"* → *"Se ponen 2 lonchas de queso provolone en cada cuenco [recipe_184677_c00]"*.
- ✅ *"¿Cómo se hace un cocido madrileño tradicional?"* → *"No lo sé: las recetas disponibles no contienen esa información."*
- ❌ **Recuperación** (4 de 11 fallos). *"How long does it take to cook the polenta until it thickens…?"*: hay decenas de recetas de polenta, la buscada no entra en las 5 primeras y el modelo responde *"about 10 minutes"* con otra receta (bien citada). Lo mismo con *"asar el pavo"*; en qa02_es la traducción de *nuggets de mero* no recupera la receta y el sistema dice "no lo sé".
- ❌ **Generación** (7 de 11). Con la receta en el contexto, el modelo de 8B la lee mal: *"No, the Creamy Potato Soup… does not include any type of cheese"* cuando la receta lleva cheddar (qa01); *"no hay que esterilizar los tarros"* cuando la receta dice hervirlos (qa09); se abstiene con la receta delante (qa16_es) o deja fuera parte de la respuesta (qa34).
- ⚠️ **Juez**: en la revisión manual la única discrepancia es qa09, que el juez da por fiel aunque su conclusión ("no hay que esterilizar") contradice el fragmento que cita; fuera de la muestra le pasa lo mismo con qa01. El juez detecta bien lo que no está en el contexto, pero no las conclusiones que lo contradicen, así que la fidelidad de 0,99 es optimista. Las respuestas incompletas (qa05_es, qa16, qa23, qa35) las consideramos fieles: omiten datos, pero no inventan nada.

## Cómo reproducir los resultados
1. `pip install -r Hito1/requirements_hito1.txt -r Hito2/requirements_hito2.txt`, `python -m spacy download en_core_web_sm` y `ollama pull llama3.1:8b`.
2. Clave del servidor UC3M en el entorno (no está en el repositorio): `$env:UC3M_LLM_KEY = "<clave>"`.
3. **Índice y evaluación**: desde `Hito2/`, `jupyter nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=10800 hito2_rag.ipynb`. La sección 2 construye el índice en `Hito2/index/` (ChromaDB, no se versiona; ~25 min con `multilingual-e5-base` y ~90 min con `bge-m3` en CPU, reanudable si se corta); la 3 calcula la tabla de recuperación; la 5 lanza la evaluación de la generación (~10 min) y escribe los resultados en `Hito2/results/`.
4. **Comprobación del juez**: con `data/judge_check_contexto.md` delante, rellenar `humano_fiel` y `humano_relevante` (si/no) en `data/judge_check.csv` y ejecutar la §0 y la §5.2 del notebook, que cruza la revisión con el veredicto del juez (`results/judge_sample.csv`).

## Uso de herramientas de IA generativa
- **En el sistema**: `llama3.1:8b` (traducción de consultas y generación) y `qwen3:8b` (generación de preguntas de evaluación y juez).
- **Asistente de código**: Claude Code (Claude Opus 5.5) para implementar los módulos de `Hito2/rag`, el notebook y los experimentos, proponer la revisión del conjunto de preguntas y las traducciones al español, y redactar `README_Hito2.md` y este documento.
