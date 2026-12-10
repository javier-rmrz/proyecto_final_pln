# MILESTONE 2 — Sistema RAG

**Grupo:** Samuel Ruiz Valera, Javier Ramírez Zarzoso, Jorge Sabariego Martos, Alejandro Martín Martínez · **Aplicación:** A. Chatbot sobre base de datos documental
**Repositorio:** https://github.com/javier-rmrz/proyecto_final_pln · **Commit del hito:** ⟨hash del commit entregado, tras fusionar en `main`⟩

Usamos la misma colección que en el Hito 1 (10.000 recetas de Food.com), la misma unidad de indexación
(cada receta es un único fragmento `<doc_id>_c00`) y las mismas consultas (`Hito1/data/queries.jsonl`),
evaluadas igual, a nivel de documento. Todo el trabajo está en `Hito2/hito2_rag.ipynb`, ya ejecutado.

## Decisiones
| Componente | Elección y motivo |
|---|---|
| Embeddings | `BAAI/bge-m3`, multilingüe, con una longitud máxima de 8.192 tokens. Nuestras recetas tienen 183 tokens de mediana, 637 en el p99 y 1.547 como máximo, así que no se trunca ninguna (0 %). Lo comparamos con `intfloat/multilingual-e5-base` (máximo 512 tokens, trunca el 2,6 %), que recupera peor. |
| Consultas en español | Antes de buscar, el LLM traduce la pregunta al inglés. Con `bge-m3` sin traducir, el Recall@10 en español se queda en 0,35; traduciendo sube a 0,76. |
| Base vectorial | ChromaDB persistente con similitud del coseno (HNSW). |
| k | 5 fragmentos en el contexto. Las recetas van enteras salvo las que pasan de 350 palabras, que se cortan (un 2,1 % del corpus y ninguna de las que usamos en la evaluación). El contexto del LLM es de 6.144 tokens. |
| Fusión y re-ranking | La fusión RRF con BM25 empeora los resultados, también con la consulta traducida. El re-ranking con cross-encoder sobre la consulta traducida es la mejor variante en los dos idiomas (Recall@10 de 0,88), y en GPU solo añade unos 0,1 s por consulta. No lo hemos metido en el chatbot evaluado porque las respuestas y la revisión manual del juez se hicieron sin él, y cambiarlo nos obligaría a repetir las dos cosas. Lo dejamos para el proyecto final. |
| LLM | `llama3.1:8b` en Ollama local (el mismo modelo está en el servidor UC3M), con temperatura 0, top-p 0,9 y semilla fija. |
| Prompt | Lleva los fragmentos con su identificador (`[recipe_123_c00]`) y pide responder solo con el contexto, citar los fragmentos usados y, si el contexto no tiene la respuesta, decir exactamente *"No lo sé: las recetas disponibles no contienen esa información."*. También pide responder en el idioma de la pregunta, traduciendo lo que se saca de las recetas. |
| "No lo sé" sin LLM | Si la similitud del mejor fragmento no llega a un umbral (0,579, calibrado con las 68 consultas del Hito 1, que no forman parte de la evaluación), el sistema contesta "no lo sé" sin llamar al LLM. |

## Recuperación frente al baseline (34 consultas, a nivel de documento)
| Variante | R@5 en | R@10 en | MRR@10 en | R@5 es | R@10 es | MRR@10 es |
|---|:-:|:-:|:-:|:-:|:-:|:-:|
| TF-IDF + coseno (Hito 1) | 0,53 | 0,53 | 0,42 | 0,00 | 0,00 | 0,00 |
| BM25 (Hito 1) | 0,53 | 0,59 | 0,39 | 0,00 | 0,00 | 0,00 |
| Densa `multilingual-e5-base` | 0,59 | 0,76 | 0,53 | 0,18 | 0,21 | 0,13 |
| Densa `bge-m3` | 0,71 | 0,76 | 0,56 | 0,32 | 0,35 | 0,23 |
| Híbrida RRF: BM25 + `bge-m3` | 0,65 | 0,71 | 0,51 | 0,21 | 0,35 | 0,10 |
| `bge-m3` + re-ranking (cross-encoder) | **0,79** | **0,88** | **0,63** | 0,18 | 0,29 | 0,10 |
| **`bge-m3` + traducción de la consulta** (la del chatbot) | 0,71 | 0,76 | 0,56 | 0,62 | 0,76 | 0,52 |
| Híbrida RRF + traducción | 0,65 | 0,71 | 0,51 | 0,59 | 0,68 | 0,49 |
| `bge-m3` + traducción + re-ranking (30 candidatos) | **0,79** | **0,88** | **0,63** | **0,74** | **0,88** | **0,57** |
| `bge-m3` + traducción + re-ranking (15 candidatos) | 0,71 | 0,82 | 0,58 | 0,65 | 0,74 | 0,52 |
| `bge-m3` + traducción con `gemma2:9b` | 0,71 | 0,76 | 0,56 | 0,62 | 0,71 | 0,50 |

Las columnas `en` usan las consultas de `queries.jsonl` y las `es`, esas mismas consultas traducidas a
mano al español (`Hito2/data/queries_es.jsonl`). El cross-encoder (`ms-marco-MiniLM-L-6-v2`) solo entiende
inglés, y por eso empeora con la consulta en español y es el mejor cuando se le pasa traducida. El índice
lo calculamos en GPU: TF-IDF, BM25, `bge-m3` y la traducción dan exactamente lo mismo que en CPU, y en
`multilingual-e5-base` en español y en las híbridas cambian una o dos consultas por diferencias numéricas.

## Evaluación de cada requisito funcional
Los conjuntos de prueba están en `Hito2/data/`. Hay 36 preguntas que se pueden responder con la
colección, cada una con su respuesta de referencia (24 en inglés y 12 en español, generadas con
`qwen3:8b` y revisadas a mano), y 16 preguntas cuya respuesta no está en la colección (8 en inglés y 8 en
español).

| Requisito | Prueba | Resultado |
|---|---|---|
| Citar los documentos | 36 respondibles, comprobación automática | El 100 % de las respuestas cita solo fragmentos recuperados, y el 86 % cita la receta de la que sale la pregunta. |
| Cobertura documental | 36 respondibles | 94 % (34 de 36) contestadas con al menos una cita a la colección. |
| No responder sin información | 16 sin respuesta | Dice que no lo sabe en las 16 (12 por el umbral). En 15 usa la frase exacta; en ood15 el LLM lo dice con otras palabras. En las respondibles se abstiene sin motivo 2 veces de 36, las dos por el umbral. |
| Responder en el idioma de la pregunta | las 52 preguntas | 49 de 52 según `langdetect` y 50 de 52 revisándolas nosotros (el detector falla con una respuesta de 4 palabras). Si quitamos las 12 frases fijas del umbral y miramos solo lo que escribe el LLM, el 92 % según `langdetect`. |
| Fidelidad y relevancia | 34 respuestas, juez `qwen3:8b` (servidor UC3M) | Fidelidad 0,99, relevancia 100 % y corrección frente a la referencia 0,74 (0,81 en inglés y 0,58 en español). Revisamos a mano 15 respuestas y coincidimos con el juez en 14 de 15 en fidelidad (no en qa09) y en las 15 en relevancia. |
| Tiempo de respuesta | las 52 preguntas | 4,9 s de media (p90 de 7,7 s): 4,3 s en inglés y 5,8 s en español, por la traducción. |

Con solo 36 preguntas cada una pesa casi un 3 %, así que calculamos intervalos de confianza del 95 % por
bootstrap (10.000 remuestreos). Salen amplios: la corrección es 0,81 [0,65–0,96] en inglés y 0,58
[0,33–0,83] en español, y la receta fuente está en el contexto en el 0,89 [0,78–0,97] de los casos. La
diferencia entre idiomas hay que tomarla como orientativa.

## Sesgos y cómo los hemos comprobado
Hay dos sitios en los que el mismo LLM hace dos papeles. Para ver si eso infla los resultados, repetimos
esas dos partes con `gemma2:9b`, un modelo de otra familia que también está en el servidor UC3M, sin
volver a generar las respuestas del chatbot.

**El juez.** `qwen3:8b` escribió las preguntas y sus respuestas de referencia, y además es el que juzga
la corrección comparando con ellas. Con `gemma2:9b` como segundo juez sobre las mismas 34 respuestas, la
corrección sale 0,78 frente a 0,74, así que `qwen3:8b` no se favorece; si acaso es algo más estricto.
Los dos jueces coinciden en la corrección de 23 respuestas, en la relevancia de las 34 y en la fidelidad
de 32. En español la corrección sube de 0,58 a 0,71, por lo que parte de la diferencia entre idiomas
depende del juez. Al segundo juez le dimos además un prompt que marca las afirmaciones que contradicen el
contexto: detecta qa09 y qa09_es, que `qwen3:8b` daba por fieles, pero no qa01, y marca qa23 por error
(los 165 °F sí están en la receta que cita). Con nuestra revisión manual coincide en 14 de 15, y falla
justo en qa23.

**La traducción.** `llama3.1:8b` escribió las consultas del Hito 1 y también traduce al inglés su versión
en español, así que al traducir podría acabar recuperando sus propias palabras. Traduciendo con
`gemma2:9b`, el Recall@10 en español queda en 0,71 (frente a 0,76) y el MRR en 0,50 (frente a 0,52).
Además, las traducciones de `gemma2:9b` se parecen más a las consultas originales que las de Llama
(Jaccard de palabras de 0,67 frente a 0,61). No vemos que Llama se favorezca: la mejora por traducir, de
0,35 a 0,71–0,76, se mantiene con otro traductor.

## Ejemplos y análisis de errores
Tres ejemplos que funcionan bien:

- *"How long should the grouper nuggets be refrigerated…?"*: contesta *"30-60 minutes [recipe_102693_c00]"*.
- *"¿Cuántas lonchas de provolone se ponen en cada cuenco de sopa de cebolla francesa?"*: contesta *"Se ponen 2 lonchas de queso provolone en cada cuenco [recipe_184677_c00]"*.
- *"¿Cómo se hace un cocido madrileño tradicional?"*: no hay ninguna receta de cocido, y contesta *"No lo sé: las recetas disponibles no contienen esa información."*

De las 36 respondibles, 11 fallan (la respuesta no es del todo correcta o el sistema no responde). Hemos
mirado de dónde viene cada fallo: 3 son de recuperación, 6 de generación y 2 del umbral.

- **Recuperación** (qa16, qa23 y qa23_es): la receta buscada no entra entre las 5 primeras. En *"How long
  does it take to cook the polenta until it thickens…?"* hay decenas de recetas de polenta, la buscada no
  entra y el modelo contesta *"about 10 minutes"* a partir de otra receta, eso sí, bien citada. Con la del
  pavo asado pasa lo mismo. Las dos preguntas nombran el plato de forma muy genérica ("the polenta", "the
  turkey"), así que parte del problema está en cómo se escribieron.
- **Generación** (qa01, qa09, qa09_es, qa34, qa34_es y qa05_es): la receta está en el contexto, pero el
  modelo de 8B la lee mal. En qa01 dice que la sopa de patata *"does not include any type of cheese"*
  cuando lleva cheddar, y en qa09 y qa09_es dice que no hace falta esterilizar los tarros cuando la
  receta dice que se hiervan. En qa34 y qa34_es se deja parte de la respuesta y en qa05_es añade un
  detalle que no está en la receta.
- **Umbral** (qa02_es y qa16_es): la similitud del mejor fragmento (0,557 y 0,550) se queda por debajo
  del umbral (0,579) y el sistema contesta "no lo sé" sin llegar a llamar al LLM, aunque en qa16_es la
  receta sí estaba entre las recuperadas. Son las dos abstenciones indebidas, y es el precio de un umbral
  que bloquea las 8 preguntas fuera de dominio.

También hemos revisado al juez. En la muestra revisada a mano solo discrepamos en qa09: el juez la da por
fiel aunque su conclusión ("no hay que esterilizar") contradice el fragmento que cita, y fuera de la
muestra le pasa lo mismo con qa01. El juez detecta bien lo que no aparece en el contexto, pero no las
conclusiones que lo contradicen, así que la fidelidad de 0,99 es optimista. Las respuestas incompletas
(qa05_es, qa16, qa23 y qa35) las hemos dado por fieles, porque les faltan datos pero no se inventan nada.

## Limitaciones
- **Traducción en las respuestas guardadas.** Cuando generamos las respuestas, la traducción del LLM se
  usaba tal cual para buscar. En q18 la consulta llevaba delante *"Here is the translation:"*, y en ood06
  (*"¿Qué tiempo va a hacer mañana en Madrid?"*) el modelo no llegó a traducir porque el prompt hablaba de
  "cooking question"; esa pregunta acabó igualmente en "no lo sé" por el umbral. Ya está corregido en el
  código (`clean_translation` y un prompt nuevo). Limpiar q18 no cambia el Recall (fila "traducción
  limpia" del notebook).
- **Detección de idioma.** `langdetect` se equivoca con textos cortos: tomó ood09, que está en inglés,
  por indonesio y la tradujo sin necesidad, y clasifica la respuesta de qa02 como rumano.
- **Pocas preguntas.** Con 36 respondibles los intervalos son amplios. Además, la corrección frente a la
  referencia no la hemos revisado a mano; solo la fidelidad y la relevancia.

## Cómo reproducir los resultados
1. Instalar las dependencias con `pip install -r Hito1/requirements_hito1.txt -r Hito2/requirements_hito2.txt`
   y `python -m spacy download en_core_web_sm`. Si hay GPU NVIDIA, conviene instalar antes PyTorch con CUDA.
2. Poner la clave del servidor UC3M en una variable de entorno (no está en el repositorio):
   `$env:UC3M_LLM_KEY = "<clave>"`.
3. Desde `Hito2/`, ejecutar el notebook entero:
   `jupyter nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=10800 hito2_rag.ipynb`.
   La sección 2 construye el índice de ChromaDB, que no se sube al repositorio y se guarda en `Hito2/index/`
   (o en la carpeta que indique `PLN_INDEX_DIR`). Con una RTX 3060 de 6 GB tarda unos 4 minutos con
   `bge-m3` (poniendo `$env:EMB_BATCH = "4"`); en CPU, unos 30 minutos con `multilingual-e5-base` y unos 90
   con `bge-m3`. Si se corta, continúa donde lo dejó. La sección 3 calcula la tabla de recuperación y la
   sección 5 la evaluación de la generación.
4. Por defecto (`RUN_GENERATION = False`) la sección 5 carga las respuestas guardadas en `Hito2/results/`
   en vez de generarlas otra vez, y el segundo juez y el traductor alternativo (`gemma2:9b`) también
   reutilizan lo que guardaron. Así, con el índice hecho, el notebook tarda unos 10 minutos. Con
   `RUN_GENERATION = True` se genera todo de nuevo con `llama3.1:8b` (hace falta `ollama pull llama3.1:8b`);
   la evaluación completa tardó 7,5 minutos en GPU.
5. Para la revisión del juez, rellenar las columnas `humano_fiel` y `humano_relevante` (si/no) de
   `data/judge_check.csv`, con `data/judge_check_contexto.md` delante, y ejecutar las secciones 0 y 5.2
   del notebook, que comparan la revisión con lo que dijo el juez (`results/judge_sample.csv`).

## Uso de herramientas de IA generativa
- **Dentro del sistema**: `llama3.1:8b` para traducir las consultas y generar las respuestas, `qwen3:8b`
  para generar las preguntas de evaluación y como juez, y `gemma2:9b` como segundo juez y traductor
  alternativo para comprobar los sesgos. El generador y los jueces van con temperatura 0.
- **Asistente de código**: hemos usado Claude Code como apoyo en la corrección del código del sistema RAG
  y de la evaluación, así como en los scripts del notebook, y para revisar el trabajo frente al enunciado.
  También preparó una propuesta de revisión de las preguntas de evaluación y de las traducciones al
  español, que el grupo comprobó frente a cada receta antes de darla por buena. La revisión manual del
  juez la hicimos nosotros.
