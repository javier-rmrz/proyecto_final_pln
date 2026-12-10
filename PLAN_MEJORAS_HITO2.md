# Traspaso: estado del proyecto y plan de mejoras del Hito 2

Documento de trabajo. Escrito el 10/12/2026 para continuar en un chat nuevo. (Se pensó para no versionarlo, pero
Alejandro lo incluyó en su commit `16c7f09`, junto con `REVISION_BLOQUE2.md`: decisión suya.)
Leer entero antes de tocar nada.

---

## 0. Estado al cerrar el segundo chat (10/12/2026, noche) — EMPEZAR AQUÍ

**Entrega del Hito 2: viernes 11/12/2026 23:59** (`MILESTONE_2.md` + hash del commit).

### Qué falta para el Hito 2 (todo es de Alejandro y del grupo; no hace falta el servidor UC3M)
1. ☐ **Revisar y commitear lo último** (sin commit): §5.4 del notebook (segundo juez `gemma2:9b` y BERTScore) y
   §6, `rag/judge_compare.py` (nuevo), `results/judge_gemma2-9b.jsonl` y `results/bertscore_xlmr.jsonl` (nuevos),
   `MILESTONE_2.md`, `README_Hito2.md`, `requirements_hito2.txt` (+ `bert-score`, `scipy`) y este fichero.
2. ☐ **Decidir con el grupo qué versión del Hito 2 va a `main`.** Jorge tiene en `origin/Jorge` (`dc67134`,
   `79d7e6b`, 10/12 tarde) otra versión de las mismas mejoras, hecha sobre las respuestas antiguas: 36 preguntas,
   recetas cortadas a 350 palabras, re-ranking medido pero **no** en el chatbot, Ollama local, revisión del juez
   14/15. Las dos ramas parten de `3355236` y tocan los mismos 8 ficheros (`MILESTONE_2.md`, `README_Hito2.md`,
   `hito2_rag.ipynb`, `rag/{chatbot,chunking,eval_generation,llm}.py`, `results/retrieval_metrics.csv`), así que
   fusionar las dos dará conflictos en todos: hay que elegir una como base. Ojo: las dos tienen
   `Hito2/results/judge_gemma2-9b.jsonl`, con contenido distinto (Jorge: 36 filas, respuestas antiguas; esta rama:
   48, respuestas actuales). De la rama de Jorge se podría aprovechar la fila "traducción con `gemma2:9b`" de la
   tabla de recuperación y la latencia del re-ranking en GPU (~0,1 s), si se quiere.
3. ☐ **Fusionar en `main` y publicar** (`origin/main` sigue en `3355236`).
4. ☐ **Hash del commit (#1)** en `Hito2/MILESTONE_2.md:4` y `Hito1/MILESTONE_1.md:4`: el del commit de `main` que
   se entrega; va en un commit pequeño posterior (un commit no puede contener su propio hash).
5. ☐ **Entregar** en Aula Global `MILESTONE_2.md` + hash antes del viernes 11/12 a las 23:59.

No hay que lanzar más evaluaciones: todo el notebook tiene salidas y los resultados están en `Hito2/results/`.

| Bloque | Estado |
|---|---|
| 0 – entorno e índices | ☑ |
| 1 – código sin LLM | ☑ hecho y commiteado por Alejandro (`16c7f09`) |
| 2 – datos | ☑ hecho; traducciones aprobadas e incorporadas (48 = 24 EN + 24 ES); commiteado (`16c7f09`) |
| 3 – recuperación | ☑ hecho el 10/12; ranker elegido: re-ranking top-30 |
| 4 – generación en validación | ☑ hecho; **decidido por Alejandro (10/12): k = 5, prompt actual, umbral 0,579** |
| 5 – evaluación final | ☑ hecho el 10/12 a las 21:00 (ver "Bloque 5") |
| 6 – notebook + MILESTONE | ☑ hecho el 10/12 noche (ver "Bloque 6"); commiteado (`16c7f09`); falta el hash (#1) |
| 6b – segundo juez y BERTScore (#10) | ☑ hecho el 10/12 noche (notebook §5.4), **sin commit** |
| 7 – revisión → commit → entrega | ◐ **lo hace Alejandro** (10/12: "el commit lo haré cuando quiera"; no proponer ni hacer el commit): `16c7f09` hecho y publicado en `origin/mejoras-hito2-alejandro`; falta lo de "Qué falta para el Hito 2" |

**Commits**: los bloques 1–6 y la revisión manual nueva están en `16c7f09` ("hito2_alejandro", publicado en
`origin/mejoras-hito2-alejandro`). Sin commit queda solo lo del paso 1 de arriba.

☑ Hecho (10/12): las 12 traducciones se añadieron a `qa_eval.jsonl` (24 EN + 24 ES pareadas) y se borró
`qa_eval_es_nuevas.jsonl`.

### Bloque 3: resultados (10/12, sin commit)
Notebook §3 reescrita y comprobada ejecutando §0–§4.1 en una copia (el notebook real queda **sin salidas** en esas
celdas; se re-ejecuta entero en el bloque 6):
- La tabla única tiene ahora tres grupos de columnas: `en`, `es` (sin traducir) y `es→en` (traducida por el LLM);
  desaparece la fila "+ traducción". Filas nuevas: fragmentos ~200 y ~100 palabras, re-ranking top-30 y top-15.
  La fila e5 ya sale con los números nuevos (ES 0,176/0,206/0,128). `results/retrieval_metrics.csv` actualizado.
- Traducciones guardadas y reutilizadas: `results/queries_es_traducidas.jsonl` (34) y
  `results/preguntas_traducidas.jsonl` (24 ES de `qa_eval` incluidas las 12 nuevas + 8 ES de `unanswerable`;
  la §4.1 la usa también). **Errores del traductor** (útiles para el análisis): qa02_es "mero" → *mackerel*,
  qa36_es "lenguado" → *cod*.
- §3.1 nueva: receta fuente en el top-3/5/10 de las preguntas de `qa_eval` por sistema + tabla de las preguntas
  que cambian. §3.3 McNemar ampliado.

| 34 consultas, R@10 (MRR) | en | es→en | qa_eval fuente top-5 (48: 24 EN + 24 ES) |
|---|:-:|:-:|:-:|
| BM25 | 0,59 (0,39) | 0,56 (0,38) | 22 + 17 |
| bge-m3 receta completa | 0,76 (0,56) | 0,76 (0,52) | 22 + 22 = 44 |
| bge-m3 c200 | 0,76 (0,54) | 0,76 (0,54) | 22 + 21 |
| bge-m3 c100 | 0,79 (0,62) | 0,71 (0,45) | 22 + 20 |
| Híbrida RRF (con es→en) | 0,71 (0,51) | 0,68 (0,49) | 24 + 20 |
| **+ re-ranking ms-marco top-30** | **0,88 (0,63)** | **0,88 (0,57)** | **24 + 24 = 48** |
| + re-ranking top-15 | 0,82 (0,58) | 0,74 (0,52) | 24 + 24 |

(La columna de `qa_eval` sale del script con las 48; el notebook, con `qa_eval.jsonl` actual, muestra 24 + 12.)
- **#7**: fragmentar no compensa: c100 gana 1 consulta EN pero pierde 2 en es→en y 2 en `qa_eval` (qa16, qa23,
  qa02_es, qa23_es salen del top-10). Se queda la receta completa. Ninguna diferencia significativa (McNemar p ≥ 0,5).
- **#11**: re-ranking top-30 + traducción: +4 consultas en EN y en es→en (p = 0,34 y 0,22, no significativo con 34)
  y, en `qa_eval`, la fuente entra en el top-5 en las 48 (0 perdidas; entran qa16, qa23, qa23_es, qa18_es;
  p = 0,125). Top-15 es peor que top-30 (−5 en es→en, p = 0,06). Latencia en CPU local: 1,1–2,5 s por consulta
  según la carga (top-15 ≈ 1 s). `bge-reranker-v2-m3` no probado (no está descargado, 2,3 GB; opcional).
- **#12**: la híbrida con la consulta traducida sigue por debajo de la densa (0,68 frente a 0,76): no era solo
  una comparación injusta; BM25 empuja recetas que comparten palabras sueltas.
- Traducir sigue siendo imprescindible: bge-m3 con español sin traducir 12/34 en el top-10 frente a 26/34 (p = 0,0001).
- ☑ **Ranker elegido por Alejandro (10/12): re-ranking top-30.** Hecho en la celda del chatbot (§4) y en la tabla de
  decisiones de §4. Falta reescribir las conclusiones (bloque 6).

### Bloque 4: resultados (10/12 noche, sin commit) — decidido: k = 5, prompt actual, umbral 0,579 (celda de decisión en §4.2)
Código nuevo/cambiado:
- `rag/chatbot.py`: `RAGConfig.prompt` ∈ {"base", "quote" (#14a), "en_translate" (#13)}; `split_evidence`,
  `fix_translated_ids` (al traducir, el LLM cambiaba `[recipe_…]` por `[receta_…]`); caché de traducciones en el bot.
- `rag/eval_generation.py`: `apply_threshold(rows, t)` simula el umbral sobre resultados sin umbral; las filas guardan
  `t_translation`, `evidence`, `llm_output`, `raw_answer_en`.
- `rag/validation.py` (nuevo): `CONFIGS`, `run_config`, `load_results`, `threshold_curve`; `python -m rag.validation`.
- Resultados: `results/validacion/{k3_base,k5_base,k10_base,k5_quote,k5_en_translate}_{answerable,unanswerable}.jsonl`
  (~57 min de UC3M con dos procesos en paralelo). Se usaron los `val_*.jsonl` aún sin revisar: si la revisión del
  bloque 2 los cambia, repetir (`python -m rag.validation` tras borrar los ficheros).
- Notebook: §4.2 nueva (4 celdas, carga los resultados guardados; `RUN_VALIDATION=False`).

Validación (32 respondibles + 22 sin respuesta), con el umbral actual 0,579:

| config | corrección (EN / ES) | fidelidad | cita fuente | idioma* | abst. indebida | "no lo sé" sin resp. | generación (s) |
|---|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| k3 base | 0,81 (0,75 / 0,88) | 0,98 | 94 % | 96 % | 1/32 | 21/22 | 3,3 |
| **k5 base** | **0,83 (0,81 / 0,84)** | 0,97 | 91 % | 94 % | 1/32 | 20/22 | 5,3 |
| k10 base | 0,83 (0,78 / 0,88) | 0,94 | 91 % | 93 % | 1/32 | 22/22 | 7,7 |
| k5 evidencia literal | 0,83 (0,81 / 0,84) | 0,81** | 91 % | 98 % | 0/32 | 20/22 (17 sin umbral) | — |
| k5 inglés→traducir | 0,81 (0,81 / 0,81) | 0,93 | 84 % | 98 % | 2/32 | 22/22 | — |

\* el detector marca como portugués respuestas cortas en español ("Cocínalas durante aproximadamente 30 minutos":
PT 0,57 / ES 0,42): revisar a mano en la evaluación final. \*\* artefacto: las respuestas salen telegráficas
("3 tablespoons.") sin cita en línea y el juez no las encuentra; pero sin umbral contesta 5/22 sin respuesta
(lacón con grelos con una receta de bacon). Ninguna diferencia de corrección es significativa (bootstrap pareado).
- **Umbral**: el LLM solo, sin umbral, ya dice "no lo sé" en 20/22 (k5) y el total no cambia con ningún umbral
  entre 0 y 0,64; el umbral solo decide quién rechaza (y ahorra llamadas). Respondibles de validación: coseno mín.
  0,607; fuera de dominio máx. 0,578; platos ausentes 0,522–0,771. El criterio de §4.1 con Hito 1 + validación da
  el mismo umbral, 0,579 (bloquea 16/22 sin LLM y 0/32 respondibles).
- **Recomendación**: k = 5, prompt actual, umbral 0,579 (no cambiar nada). Alternativa: k = 10 (22/22 abstenciones
  pero +2,4 s de generación y `num_ctx` 8192). Descartar evidencia literal e inglés→traducir (no mejoran).
- ☑ Decisión escrita en §4.2; la celda del chatbot pasa `prompt="base"` explícito. Siguiente: bloque 5 (añadir antes
  las 12 filas de `qa_eval_es_nuevas.jsonl` a `qa_eval.jsonl`, una vez aprobadas). La §5 del notebook evalúa con el
  `bot` de §4 (re-ranking, k = 5, umbral de §4.1); ~20–25 min en UC3M con el juez.

### Bloque 5 (10/12 noche)
- Alejandro aprobó las 12 traducciones: añadidas a `qa_eval.jsonl` (CRLF, como el resto) y borrado
  `qa_eval_es_nuevas.jsonl`. Markdown de §5 actualizado (48 respondibles, 64 en idioma, "24 por idioma").
- §5: la celda de evaluación guarda `results/generation_{answerable,unanswerable}.jsonl` y, si ya existen, los
  CARGA (`RUN_GENERATION_EVAL = False`): re-ejecutar el notebook en el bloque 6 no repite la evaluación. Se
  borraron los resultados viejos del Hito 2 (siguen en git, commit 3355236).
- Primer intento del notebook entero: el servidor UC3M cortó la conexión a mitad de la §5 y se perdió la pasada.
  `rag/llm.py`: `LLMClient.retries = 3` (reintentos a 10/30/90 s ante ConnectionError, Timeout y 5xx/429).
- Se ejecuta el notebook sobre una copia (`run_partial.py` del scratchpad, nbclient con cwd = Hito2) y, si va bien,
  se copia la salida sobre `hito2_rag.ipynb`.
- `results/judge_sample.csv` y `data/judge_check.csv` son de las respuestas VIEJAS: la §5.2 compara la revisión
  humana antigua con el juez antiguo (14/15). Decidir si se repite la revisión sobre las respuestas nuevas.
- ☑ **Hecho a las 21:00**: notebook entero ejecutado (sin errores, 0 reintentos; §5 en 15,2 min) y copiado sobre
  `hito2_rag.ipynb` con salidas. Resultados en `results/generation_*.jsonl` (se cargan al re-ejecutar).

**Resultados finales** (`qa_eval` 48 = 24 EN + 24 ES pareadas; `unanswerable` 16) frente al Hito 2 original (36 + 16):

| | Hito 2 original | ahora | EN / ES |
|---|:-:|:-:|:-:|
| Corrección (juez) | 0,74 (EN 0,81, ES 0,58) | **0,81** [0,71; 0,91] | 0,875 / 0,75 (EN−ES +0,125, p = 0,22) |
| Fuente en el contexto | 32/36 | **48/48** | 24 / 24 |
| Cita la receta fuente | 86 % | **92 %** | 100 % / 83 % (p = 0,03) |
| Citas válidas / con cita | 100 % / 100 % | 100 % / 100 % | |
| Cobertura documental | — | 95,8 % (46/48) | 100 % / 91,7 % |
| Abstención sin respuesta | 16/16 (12 umbral) | **16/16** (12 umbral) | |
| Abstención indebida | 2/36 | 2/48 (qa16_es umbral 0,550; qa36_es LLM) | |
| Idioma (`lingua`) | 49/52 | 58/64 (90,6 %) | 100 % / 81 % |
| Fidelidad · con contradicción | 0,99 · — | 0,968 · 4,3 % (2/46) | |
| Relevancia | 100 % | 97,8 % | |
| Fallos rec. / gen. / umbral | 3 / 6 / 2 (recalc.) | **0 / 11 / 1** | |
| Tiempo medio (p50 / p90) | 4,9 s | 5,7 s (2,8 / 11,6) | EN 2,3 s / ES 9,2 s |

- **Idioma, revisión a mano de los 6**: detector equivocado en qa01_es (→pt), qa07_es (→de), qa18_es ("topping" →en),
  todas en español; mezcla real en qa04_es ("Fry a few at a time… o hasta dorados"), qa09_es (cita la receta en
  inglés) y qa28_es ("Simmer for 10 min."). A mano: **61/64 (95 %)**.
- **Tiempo ES**: traducción 4,8 s + re-ranking/búsqueda 1,4 s + generación 4,9 s. EN: recuperación 1,6 s (re-ranking
  en CPU), generación 0,7 s (servidor UC3M poco cargado a esa hora). Comentarlo en el MILESTONE.
- **Errores de generación** (11): qa01 vuelve a decir que no lleva queso (corrección 0, el juez marca not_found, no
  contradicción); qa23/qa23_es/qa34_es mezclan recetas de pavo del contexto (la fuente está, pero el LLM toma otra);
  qa17_es y qa30_es con 1 contradicción cada una; qa36_es "no lo sé" (la traducción dice *cod*, no *sole*); resto
  respuestas incompletas (0,5): qa13, qa34, qa07_es, qa35_es.
- Demo de §4: "brochetas de pollo al estilo de Oriente Medio" responde con *Indian Grilled Fish Skewers* (re-ranking
  + LLM eligen otra receta): buen ejemplo para el análisis.
- El notebook ejecutado contiene rutas locales en algunas advertencias (C:\Users\…): revisar en el bloque 6.

### Bloque 6 (10/12 noche, sin commit)
- Notebook: introducción (§0), nota en §5.2 (la revisión humana es de las respuestas viejas) y conclusiones (§6)
  reescritas con los números nuevos. Solo markdown: las salidas son las de la ejecución de las 21:00 (no hay rutas
  locales en las salidas; notebook válido, 21/21 celdas de código con salida).
- `MILESTONE_2.md` reescrito: decisiones (re-ranking, receta completa, k/prompt/umbral elegidos en validación con
  su tabla), tabla de recuperación con columnas en / es / es→en y filas de fragmentación y re-ranking top-15,
  requisitos con IC, cobertura documental (#9), errores recuperación/generación/umbral (#2: 0 / 11 / 1),
  comparación con la versión anterior, reproducción (Colab, UC3M_LLM_KEY, `rag.validation`,
  `RUN_GENERATION_EVAL`) y uso de IA.
- `README_Hito2.md`: estructura con los ficheros nuevos, conjuntos (48 pareadas, validación) y reproducción.
- `colab/embed_corpus.py`: docstring corregido (citaba `build_index_from_cache`, que no existe).
- **Pendiente**: #1 hash del commit en `Hito2/MILESTONE_2.md:4` y `Hito1/MILESTONE_1.md:4` (después del commit
  y de fusionar en `main`); decidir si se repite la revisión manual del juez sobre las respuestas nuevas
  (si se repite: borrar `results/judge_sample.csv`, re-ejecutar §5.2 para generar la muestra nueva, rellenar
  `data/judge_check.csv` y regenerar `data/judge_check_contexto.md`).
- ☑ **Revisión manual del juez repetida** (Alejandro, sesión lateral, 10/12 ~21:25) sobre la muestra nueva
  (`judge_sample(seed=7)` de las respuestas actuales): juez 15/15 fiel y relevante; coincidencia **12/15 en
  fidelidad** (no fieles para Alejandro: qa18, qa23_es, qa34_es, por mezcla de recetas/pasos) y **13/15 en
  relevancia** (qa09, qa13). Fidelidad humana 0,80 frente a 0,97 del juez: juez indulgente. Las versiones antiguas
  quedan como `data/judge_check_v1.csv`, `data/judge_check_contexto_v1.md`, `results/judge_sample_v1.csv`.
  §5.2 re-ejecutada (solo esa celda; salida guardada), textos de §5.2, §6, MILESTONE y README actualizados.
- **No versionar**: `PLAN_MEJORAS_HITO2.md`, `REVISION_BLOQUE2.md`.

Después (ya hecho, ver arriba): bloque 4 con `val_answerable.jsonl` + `val_unanswerable.jsonl` (k ∈ {3,5,10}, prompts actual / cita
literal / inglés→traducir, curva del umbral) → **decidir con Alejandro** → bloque 5 sobre `qa_eval` (48) +
`unanswerable` (16) → bloque 6. Si se elige k=10, subir `num_ctx` del generador a 8192.

---

## 1. Contexto

- **Proyecto**: Proyecto Final de PLN (Máster IA Aplicada, UC3M). Grupo: Samuel Ruiz, Javier Ramírez,
  Jorge Sabariego, Alejandro Martín. **Aplicación A: chatbot sobre base documental.**
- **Corpus**: 10.000 recetas de Food.com (inglés), cada receta = un único fragmento `recipe_<id>_c00`.
- **Repo**: https://github.com/javier-rmrz/proyecto_final_pln (público).
- **Rama de trabajo**: `mejoras-hito2-alejandro`, creada desde `main` (3355236, commit del Hito 2 de Samu).
  **Sin publicar.** Samu no va a tocar el notebook.
- **Enunciado**: `C:\Users\Alejandro\Downloads\20261109_Final_Project.pdf` (+ `_slides.pdf`).
  La clave del servidor UC3M está en la Figura 10 de ese PDF.

### Fechas (confirmadas en Aula Global, aviso del 4/12)
- **Hito 2: viernes 11/12/2026 a las 23:59.** Aún no entregado. Se entrega `MILESTONE_2.md` + id del commit.
- **Hito 3 cancelado.** Pesos: Hito 1 = 7,5 y Hito 2 = 12,5 puntos.
- **Proyecto final: 11/01/2027 23:59** (repo + PDF de máx. 2 páginas). Presentaciones 14 y 15/01, 16–18 h.
- El profesor pide no lanzar evaluaciones completas en las últimas horas (el servidor UC3M se satura).

### Indicaciones del Hito 2 en Aula Global (resumen)
- Misma colección, **misma unidad de indexación** y mismo `queries.jsonl` que el Hito 1, evaluación a nivel
  de documento (mejor fragmento por documento, sin repetidos). Si se fragmenta, TF-IDF/BM25 se recalculan
  sobre los fragmentos.
- Modelo de embeddings multilingüe: indicar `max_seq_length` y % truncado.
- Una única tabla de recuperación: baseline, densa (Chroma, coseno), opcional híbrida RRF y re-ranking.
- Prompt con fragmentos e ids; responder solo con contexto; citar; decir que no lo sabe. Temperatura 0.
- Evaluación: un conjunto y un número por requisito (citas, abstención con 10–20 preguntas sin respuesta,
  fidelidad y relevancia con juez LLM comprobado a mano en una muestra). Ejemplos y análisis de errores
  (recuperación frente a generación). Instrucciones para reproducir.
- La clave UC3M no puede estar en el repo: variable de entorno `UC3M_LLM_KEY`.

### Reglas acordadas con Alejandro
- **No hacer commit sin que lo revise.** Nunca publicar la rama sin pedirlo.
- `MILESTONE_2.md` aún no está entregado: se puede editar directamente.
- **LLMs vía servidor UC3M** (`https://yiyuan.tsc.uc3m.es`, API de Ollama, cabecera `X-API-KEY`):
  generación y traducción con `llama3.1:8b`, juez `qwen3:8b`, generación de preguntas con `qwen3:8b`,
  **segundo juez `gemma2:9b`** (decidido el 10/12: otra familia, el más rápido; `gemma3:12b` no está en UC3M).
  **Solo un LLM generador** (`llama3.1:8b`): no se comparan otros generadores (falta tiempo y cómputo).
- **GPU: Google Colab T4 con Colab CLI** (embeddings del corpus, reranker grande si hace falta). Si Colab
  falla, Kaggle. El segundo juez ya NO necesita Colab (va en UC3M).
- No instalar Ollama local: no hay GPU (Core Ultra 5 228V, 32 GB RAM, sin WSL).
- Umbral, k y prompt se eligen con un **conjunto de validación** distinto del de evaluación; los números
  finales se dan una sola vez sobre `qa_eval.jsonl` + `unanswerable.jsonl`.

---

## 2. Estado actual del entorno (bloque 0: HECHO)

- **venv**: `venv/` en la raíz, Python 3.12 (uv), con `Hito1/requirements_hito1.txt`,
  `Hito2/requirements_hito2.txt`, jupyter e ipykernel. spaCy `en_core_web_sm` 3.8.0 instalado con
  `uv pip install "en_core_web_sm @ https://github.com/explosion/spacy-models/releases/download/en_core_web_sm-3.8.0/en_core_web_sm-3.8.0-py3-none-any.whl"`
  (`python -m spacy download` falla con venvs de uv).
- **Índice ChromaDB local** en `Hito2/index/` (659 MB, ignorado por git), 4 colecciones cargadas desde
  los vectores calculados en Colab (`Hito2/index/cache/*.npy` + `*.jsonl`):
  `multilingual-e5-base-whole`, `bge-m3-whole` (el del chatbot), `bge-m3-c200` (11.467 fragmentos),
  `bge-m3-c100` (18.213 fragmentos). Fragmentos con `chunk_corpus(docs, max_words=N, overlap_sentences=1)`.
- **Cambios sin commit en la rama**:
  - `Hito2/rag/dense.py`: nueva `load_cached_embeddings()` y `build_index(..., cache_dir=...)` que usa los
    vectores precalculados si existen. En el notebook hay que pasar `cache_dir=INDEX_DIR / "cache"`.
  - `Hito2/colab/embed_corpus.py` (nuevo): calcula en GPU los 4 índices (float32) y guarda npy + jsonl.
  - Este fichero (`PLAN_MEJORAS_HITO2.md`), que no se versiona.
- **Verificación del índice** (34 consultas, igual que el notebook):

  | Índice | R@5 en | R@10 en | MRR en | R@5 es | R@10 es | MRR es |
  |---|:-:|:-:|:-:|:-:|:-:|:-:|
  | bge-m3 whole | 0,706 | 0,765 | 0,562 | 0,324 | 0,353 | 0,233 |
  | e5-base whole | 0,588 | 0,765 | 0,527 | 0,176 | 0,206 | 0,128 |
  | bge-m3 c200 | 0,676 | 0,765 | 0,544 | 0,324 | 0,353 | 0,230 |
  | bge-m3 c100 | 0,706 | **0,794** | **0,622** | 0,324 | 0,353 | 0,200 |

  bge-m3 whole coincide exactamente con la tabla del Hito 2. e5 en español sale distinto (antes
  0,147/0,147/0,094) por diferencias numéricas GPU/CPU en 2 consultas: **actualizar esa fila**.
  Fragmentar a 100 palabras mejora algo en inglés (+1 consulta en R@10, +0,06 MRR) y empeora el MRR en
  español: no concluyente con 34 consultas.

### Bloque 1 (10/12): notas para seguir
- Idioma con `lingua-language-detector` 2.2.0 (instalado en el venv y en `requirements_hito2.txt`), restringido a
  `LANG_NAMES`, quitando los ids citados; regla: ASCII + confianza < 0,6 + inglés segundo → `en`. Acierta todas las
  preguntas (ood09 ya es `en`) y qa02/qa14/qa28. **No detecta mezclas** (qa04_es, qa09_es salen `es`): eso se sigue
  revisando a mano o se ataca con #13.
- Cada fila de `run_answerable` guarda `max_words_per_doc`; `rag.rejudge` lo usa para reconstruir el contexto
  (las filas antiguas, sin él, usan 350). Juez con `num_ctx=8192`.
- Si en #8a se prueba k=10, subir `num_ctx` del generador a 8192 (10 recetas largas pasan de 6.144 tokens).
- `summarize` añade "Cobertura documental", "respuestas con alguna contradicción" y "Fallos recuperación / generación / umbral".

### Servidor UC3M
- **Clave corregida el 10/12** (tenía delante `X-API-KEY:`); `/api/tags` responde 200. En el servidor NO está
  `gemma3:12b` (sí `gemma2:9b`, `mistral:7b`, `mixtral:8x22b`, `llama3.3:70b`, `qwen3:32b`).
- Tiempo de los 3 juicios de una respuesta (qa01, prompt nuevo de contradicciones): qwen3:8b 16,5 s · gemma2:9b
  13,6 s · mistral:7b 22,8 s · mixtral:8x22b 504 tras ~400 s (inviable). Los tres pequeños detectan la
  contradicción de qa01 (fidelidad 0, 1 contradicción).
- Accesible desde la red de casa sin VPN (sin clave devuelve 401).
- ☑ Clave guardada en la variable de usuario `UC3M_LLM_KEY` (ver arriba). El código la lee del entorno.
  Si una sesión de Claude no la ve (se abrió antes de guardarla), en cada comando:
  `$env:UC3M_LLM_KEY = [Environment]::GetEnvironmentVariable("UC3M_LLM_KEY","User")`.
- ☑ El notebook ya genera en UC3M (`GEN_URL = UC3M_URL`, bloque 1). Como cambia el entorno respecto a la GPU
  de Samu, **los números finales se miden de nuevo en UC3M** (latencias distintas del 4,9 s de antes).

### Colab CLI en Windows (v0.8.1, plan gratuito, 0 unidades de cómputo; la T4 funciona)
- Usar `export PYTHONIOENCODING=utf-8 MSYS_NO_PATHCONV=1` en Git Bash (si no, convierte `/content/...`).
- `colab new -s pln --gpu T4`, `colab exec -s pln -f script.py` (funciona; el script local se envía),
  `colab stop -s pln`. Los scripts deben ir en UTF-8 **sin BOM**.
- **`colab upload` falla (500)** → en la VM se clona el repo público
  (`git clone --depth 1 https://github.com/javier-rmrz/proyecto_final_pln.git /content/proyecto_final_pln`)
  y los ficheros nuevos se escriben desde el script enviado con `exec`. Ojo: la rama local no está publicada,
  así que el código nuevo hay que incrustarlo en el script (ver cómo se hizo con `launch_embed.py`).
- **`colab download` funciona solo con ruta remota absoluta**: `colab download -s pln /content/x.npy <local>`.
- Trabajos largos: lanzarlos con `subprocess.Popen` en la VM escribiendo un log y consultar el log con exec.
- La sesión está parada. Cálculo de los 4 índices: ~25 min en T4.

---

## 3. Resultados de partida del Hito 2 (commit 3355236, referencia)

- Recuperación (34 consultas): BM25 R@10 0,59 / MRR 0,39 → bge-m3 R@5 0,71, R@10 0,76, MRR 0,56.
  Español: bge-m3 solo 0,35 → con traducción 0,77 (MRR 0,52). Reranker ms-marco: EN R@10 0,88 / MRR 0,63
  pero ES 0,29 y +1,4 s. Híbrida RRF empeora.
- Generación (36 respondibles: 24 EN + 12 ES; 16 sin respuesta): citas válidas 100 %, cita la fuente 86 %,
  abstención 16/16 (12 por umbral), abstención indebida 2/36, idioma 50/52, fidelidad 0,985, relevancia
  100 %, corrección 0,74 (EN 0,81, ES 0,58), tiempo 4,9 s (p90 7,7). Juez vs humano: 14/15 fidelidad.
- Casos concretos útiles:
  - qa01 (dice que no lleva queso y lleva cheddar), qa09 (dice que no hay que esterilizar los tarros):
    errores de lectura del LLM con la receta en el contexto.
  - qa16, qa23 (y qa23_es): la receta fuente no entra en el contexto (recuperación).
  - **qa02_es (0,557) y qa16_es (0,550): abstenciones por el UMBRAL** (`gated=True`), no del LLM.
  - qa04_es y qa09_es: respuestas que mezclan inglés y español. qa02: el detector dice `ro` en "30-60 minutes".
  - ood09 (inglés) detectado como `id` (indonesio) por langdetect → se tradujo sin motivo.
- Umbral actual 0,579 = mínimo de las 68 consultas del Hito 1 (0,589) − 0,01. Respondibles: mín. 0,550.
  Fuera de dominio: máx. 0,568 (8/8 bloqueadas). Platos ausentes: 0,514–0,682 (solo 4/8 bloqueados).

---

## 4. Lista completa de mejoras (numeración del análisis)

Estado: ☐ pendiente · ◐ a medias · ☑ hecho. Tanda: **H2** = antes del Hito 2 (11/12) · **F** = proyecto final (11/01).

### A. Fallos concretos
- ☐ **#1 Placeholder del commit** en `Hito2/MILESTONE_2.md:4` y `Hito1/MILESTONE_1.md:4`: poner el hash real
  del commit entregado. (La alarma de "commit fuera de plazo" ya no aplica: la entrega es el 11/12.) — H2 ·
  *Lo pone Alejandro después de su commit (segundo commit pequeño).*
- ☑ **#2 `error_source`** (`Hito2/rag/eval_generation.py:160`): añadir la categoría **"umbral"** cuando
  `gated=True` (y opcionalmente "abstención del LLM"). Corregir el análisis del MILESTONE: no son 4/7, son
  recuperación / generación / umbral (con los datos viejos: **3 / 6 / 2**, comprobado; antes 4 / 7: qa02_es estaba contado como
  recuperación y qa16_es como generación). Aprobado. — H2 · *Hecho: con los datos nuevos, 0 / 11 / 1, en el notebook y el MILESTONE.*
- ☑ **#3 Umbral calibrado con un conjunto de validación** de preguntas reales (con y sin respuesta), distinto
  del de evaluación. Probar varios umbrales, curva aciertos/abstenciones correctas frente a falsos rechazos,
  y **decidir con Alejandro** cuál se usa. Hacer también una pasada del LLM sin umbral (min_score=0) en
  validación para ver qué rechaza el LLM por sí solo y medir el sistema completo por umbral. — H2 ·
  *Hecho (bloque 4): umbral 0,579; sin umbral el LLM rechaza 20/22.*
- ☑ **#4 Contexto truncado a 350 palabras** (`Hito2/rag/chatbot.py:129`): subir `max_words_per_doc` a ~1.000
  (num_ctx=6144 basta: 5 recetas de ~424 palabras ≈ 2.800–3.000 tokens). — H2
- ☑ **#5 Idioma**: sustituir/robustecer langdetect (falla en textos cortos: ood09 → `id`); p. ej.
  `lingua-language-detector` restringido a idiomas plausibles, o regla "si es ASCII y parece inglés → en".
  Añadir mensajes de "no lo sé" en más idiomas (fr, it, de, pt, ca, como `LANG_NAMES`) para que la
  abstención por umbral respete el idioma. Usar el mismo detector en la métrica de idioma. — H2
- ☑ **#6 Incoherencias**: docstring de `chunking.py` (dice que "por eso se fragmenta" y que el notebook
  compara, y no lo hacía); `eval_generation.py:14` dice juez `qwen3:32b` (es `qwen3:8b`); el chatbot busca
  dos veces por pregunta (`chatbot.py:166`: `dense.search(...,1)` + `ranker.search`) → reutilizar el
  resultado cuando ranker == dense. — H2

### B. Huecos respecto al enunciado
- ☑ **#7 Fragmentación** (bloque 3: no compensa, se queda la receta completa): decidimos no fragmentar porque las recetas son cortas, pero sin datos. Experimento:
  receta completa frente a c200 y c100 (índices ya hechos), en inglés, español traducido y "fuente en el
  contexto" en las preguntas reales. Para el Hito 2 se mantiene la receta completa (las indicaciones piden la
  misma unidad que el Hito 1) y el experimento justifica la decisión. Si los fragmentos ganan claramente,
  en el final: buscar por fragmento y pasar al LLM la receta entera (recalculando baselines si cambia la
  unidad). — H2 (experimento), F (cambio, si procede)
- ☑ **#8a k ∈ {3, 5, 10}**: probarlo (en validación). — H2 · *Hecho: k = 5 (ninguna diferencia significativa).*
- ☑ **#8b Un solo LLM**: se queda así (decisión del grupo, falta de tiempo y cómputo). Decirlo en el informe.
- ☑ **#8c Prompts**: 2–3 variantes evaluadas con el mismo conjunto (en validación), tabla con corrección,
  fidelidad, idioma, abstención y tiempo. Quedarse con la mejor y justificarlo en una línea; aunque ninguna
  mejore, cuenta como metodología. Variantes candidatas: actual; "cita primero la frase literal de la receta
  y luego responde" (#14a); "responder en inglés y traducir" (#13). — H2 · *Hecho: se queda el prompt actual.*
- ☑ **#9 Cobertura documental** (en el MILESTONE y §6: 46/48 = 96 %) explícita en la tabla del MILESTONE/informe, p. ej.:
  "Cobertura documental: 94 % (34/36 respondidas con cita a la base; 86 % citan la receta fuente)"
  (recalcular con los datos nuevos). Así se ven los 3 criterios de la Tabla 3. — H2
- ☑ **#10 Sesgo del juez + BERTScore** (hecho el 10/12 noche, adelantado de F; notebook §5.4, `rag/judge_compare.py`: gemma2:9b corrección 0,79 frente a 0,81, p = 0,53, κ 0,78; mismo punto ciego que qwen3:8b frente a la revisión manual; BERTScore Spearman 0,49 en EN, inútil en ES) (10.1: `python -m rag.rejudge`) (especificación de Alejandro):
  1. Separar el juez de la generación: función/script que lea `Hito2/results/generation_answerable.jsonl`
     (pregunta, referencia, raw_answer, context_ids), reconstruya el contexto desde
     `Hito1/data/corpus_foodcom.jsonl` con los context_ids y aplique `judge_correctness`, `judge_relevance`
     y `judge_faithfulness`. Modelo y URL del juez como parámetros; guardar en `results/judge_<modelo>.jsonl`.
     Las abstenciones (refused=True) se tratan igual que ahora. — H2 (el script)
  2. Ejecutarlo con un modelo de familia distinta a Qwen (referencias) y Llama (generador): **`gemma2:9b` en el
     servidor UC3M** (decidido el 10/12; ~14 s por respuesta → ~11 min para 48 preguntas, sin Colab):
     `cd Hito2; python -m rag.rejudge --model gemma2:9b --url https://yiyuan.tsc.uc3m.es --key-env UC3M_LLM_KEY`
     → `results/judge_gemma2-9b.jsonl`. Ojo: contexto máx. de gemma2 = 8.192 tokens (el script usa
     `num_ctx=8192`; con k=5 sobra). No lanzarlo en las últimas horas antes de una entrega. — F (o H2 si sobra tiempo)
  3. **BERTScore** (`bert-score`) entre raw_answer y reference con modelo multilingüe (`xlm-roberta-large`),
     en CPU local (~50–70 pares cortos: unos minutos; Colab solo si va lento); por pregunta y media P/R/F1
     global y por idioma (en/es). — F
  4. Sección del notebook que compare los dos jueces (qwen3:8b frente a gemma2:9b): acuerdo por pregunta en
     corrección, relevancia y fidelidad, discrepancias, y tabla de BERTScore junto a la corrección del juez.
     Actualizar `MILESTONE_2.md` con el sesgo (qwen3:8b escribió las referencias y además juzgaba) y cómo se
     mitiga. — F
  **No hacer commit hasta que Alejandro lo revise.**

### C. Mejoras de rendimiento
- ☑ **#11 Re-ranking + traducción** (top-30 en el chatbot; fuente en el contexto 48/48) (especificación de Alejandro):
  1. En §3 del notebook, fila "Densa bge-m3 + traducción + re-ranking (cross-encoder)":
     `RerankedRetriever(best, doc_texts, depth=30)` con ms-marco-MiniLM, evaluada con
     `run(..., reranker, ident, [("en", q_en), ("es", q_es_tr)])`.
  2. Otra fila con el mismo reranker y `depth=15` (¿mismo recall con menos latencia?).
  3. Opcional: fila con `BAAI/bge-reranker-v2-m3` sobre `q_es` SIN traducir (¿sustituye a la traducción?),
     anotando su latencia (en CPU puede ser lenta; si hace falta, Colab).
  4. Si traducción + re-ranking mejora claramente el R@10 en español (ahora 0,77) con latencia razonable,
     configurar el chatbot con ese ranker: `RAGChatbot(ranker=reranker, dense=best, ...)`; **el umbral sigue
     usando el coseno de `best`**. Relanzar §5 y comprobar si qa16, qa23 y qa23_es tienen ya la receta fuente
     en el contexto.
  5. Actualizar `results/retrieval_metrics.csv`, la tabla y la decisión "Fusión / re-ranking" del MILESTONE.
  **No hacer commit sin preguntar.** — H2
- ☑ **#12 Híbrida con la consulta traducida** (bloque 3: sigue peor, 0,68 frente a 0,76): la fila híbrida en español mete a BM25 una consulta en español
  contra un vocabulario inglés (comparación injusta). Repetirla con `q_es_tr`. (Alejandro no lo comentó;
  es una línea, incluirlo.) — H2
- ☑ **#13 Español: "responder en inglés y traducir después"** frente al método actual (corrección ES 0,58
  frente a EN 0,81; mezclas de idioma). Como variante de prompt/pipeline en #8c. — H2 · *Probado: 0,81, no mejora.*
- ☑ **#14a Prompt "cita la frase literal y luego responde"** contra errores de lectura (qa01, qa09). Variante
  de #8c. — H2 · *Probado: misma corrección, respuestas telegráficas; no se usa.*
- ☑ **#14b Juez que detecta contradicciones**, no solo afirmaciones sin apoyo (la fidelidad 0,99 es
  optimista; qa01 y qa09 contradicen el fragmento que citan). Cambiar `FAITHFULNESS_SYSTEM`. Aprobado. — H2
- ◐ **#15 Fiabilidad estadística** (15.1 y 15.2 hechos; 15.3 queda para F) (15.1: `bootstrap_table`, `compare_systems`, `mcnemar`; celdas §3.2 y §5) (especificación de Alejandro), en este orden:
  1. **Bootstrap pareado** en `Hito2/rag/eval_generation.py`: a partir de los resultados guardados (sin
     volver a llamar al LLM), ~10.000 remuestreos de preguntas; media [IC 95 %] de corrección, fidelidad,
     "fuente en el contexto" y "cita la fuente", por idioma y para la diferencia EN−ES. Que sirva también
     para comparar dos sistemas sobre las mismas preguntas (p. ej. actual frente a reranker). Para métricas
     0/1 por pregunta (Recall@K, fuente en el contexto) añadir **test de McNemar**. Celda en el notebook.
  2. **Ampliar el español**: traducir al español las 24 preguntas en inglés de `Hito2/data/qa_eval.jsonl` que
     aún no tienen versión `_es` → las 36 en los dos idiomas (diseño pareado, mismas recetas y referencias).
     Mismo estilo que las traducciones hechas a mano (no cambiar nombres de platos ni ingredientes).
     **Alejandro las revisa antes de volver a ejecutar la evaluación** (~5 min de ejecución).
  3. Si sobra tiempo: ampliar los "platos ausentes" de `unanswerable.jsonl` de 8 a ~20 (sirve también para
     calibrar el umbral; ojo con no mezclar validación y evaluación). — 1 y 2: H2 · 3: F

### D. Menores
- ☑ **Enlace a Food.com** en las fuentes: `https://www.food.com/recipe/<id>` (como el "aquí" del ejemplo del
  enunciado). Aprobado. — H2
- ☐ **Interfaz** (Streamlit u otra): chatbot para la presentación, usando las skills de diseño
  (impeccable / taste-skill / emil-design-eng). Inspirado en chatbots reales, **que no tenga estética de IA**.
  Usa el índice local, `bge-m3` en CPU para las consultas y el servidor UC3M para el LLM. — F
- ☑ **Revisión humana del juez**: repetida por Alejandro sobre las respuestas nuevas: 12/15 en fidelidad y
  13/15 en relevancia; juez indulgente (ver "Bloque 6"). — H2

---

## 5. Plan de ejecución

### Tanda H2 (antes del viernes 11/12 23:59; lanzar las evaluaciones largas esta noche o mañana temprano)
1. ☑ **Bloque 1 – código** (sin LLM; hecho el 10/12, sin commit, pendiente de revisión): #2, #4, #5, #6, enlace Food.com, #14b, #15.1 (bootstrap + McNemar),
   #10.1 (script del juez independiente), `GEN_URL` → UC3M, `cache_dir` en la §2 del notebook. Tests rápidos.
2. ☑ **Bloque 2 – datos** (hecho el 10/12; traducciones aprobadas e incorporadas; validación: 32 respondibles 16 EN + 16 ES de recetas distintas, 22 sin respuesta; #15.2: son 12 traducciones, no 24 → 24 EN + 24 ES pareadas, en `qa_eval_es_nuevas.jsonl` hasta aprobarlas):
   - Conjunto de **validación**: ~30 preguntas respondibles (15 EN + 15 ES) generadas con `qwen3:8b` (UC3M)
     sobre recetas que no estén ni en las 34 del Hito 1 ni en las 36 de `qa_eval`, con referencia, revisadas;
     + ~20–24 sin respuesta (fuera de dominio + platos ausentes comprobados con búsqueda en el corpus).
     Guardar en `Hito2/data/val_*.jsonl`.
   - #15.2: 24 traducciones al español de `qa_eval`.
3. ☑ **Bloque 3 – recuperación** (hecho el 10/12; ranker: re-ranking top-30): #7 (whole/c200/c100, EN, ES traducido, fuente en
   contexto), #11 (traducción + reranker depth 30 y 15; `bge-reranker-v2-m3` sin traducir), #12.
4. ☑ **Bloque 4 – generación en validación** (UC3M): ranker elegido; k ∈ {3, 5, 10}; prompts (actual,
   cita literal #14a, inglés→traducir #13); curva del umbral (#3) → **decidir con Alejandro** umbral, k y
   prompt.
5. ☑ **Evaluación final** (§5) con la configuración elegida sobre `qa_eval` (36 EN + 36 ES) + `unanswerable`;
   juez `qwen3:8b` con el prompt de contradicciones; bootstrap e IC; comprobar qa16, qa23, qa23_es.
6. ☑ **Notebook y MILESTONE_2** (falta solo el hash, #1): tabla única de recuperación (con fila e5 actualizada), fragmentación, umbral,
   k, prompts, cobertura (#9), categorías de error (#2), IC, decisiones, ejemplos, instrucciones para
   reproducir (incluir Colab para el índice y la variable `UC3M_LLM_KEY`), uso de IA generativa, hash del
   commit (#1). Re-ejecutar el notebook entero con salidas visibles.
7. ◐ **Revisión de Alejandro → commit** (lo hace él; `16c7f09` hecho; falta §5.4 y decidir con el grupo frente a `origin/Jorge`) → fusionar en `main` según decida el grupo →
   entregar `MILESTONE_2.md` + hash en Aula Global.

### Tanda F (proyecto final, 11/01/2027)
- ☑ #10.2–10.4: hechos el 10/12 (§5.4). Queda para F: un juicio de fidelidad que compruebe la receta de la que sale
  cada dato (ninguno de los dos jueces ve las mezclas de recetas).
- #15.3: ampliar platos ausentes a ~20.
- #7: buscar por fragmento y pasar la receta entera, si el experimento lo justifica.
- Interfaz de chat para la presentación.
- Informe PDF de 2 páginas (decisiones, configuración LLM y BD vectorial, requisitos, alucinaciones con
  análisis concreto, evaluación según la Tabla 3 frente al baseline, conclusiones y limitaciones).

### Estimación (orientativa)
Bloque 1: 2,5–3 h · Bloque 2: 1–1,5 h + 1,5–2 h de revisión de Alejandro · Bloque 3: 1,5 h + 20–40 min de
cómputo · Bloque 4: 2 h + 2–4 h de cómputo en UC3M · Evaluación + notebook + MILESTONE: 3–4 h.
Tanda F: juez y BERTScore ~1,5 h (~11 min de UC3M + minutos de CPU), interfaz 2,5–3 h.
