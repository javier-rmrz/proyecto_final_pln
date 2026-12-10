"""
Vuelve a juzgar respuestas YA GENERADAS con otro juez LLM, sin volver a llamar al
generador (Hito 2, mejora #10: sesgo del juez).

Lee `results/generation_answerable.jsonl` (pregunta, referencia, raw_answer,
context_ids...), reconstruye el contexto que tenia el LLM a partir del corpus y de
los `context_ids` (con la misma funcion que el chatbot, `format_context`) y aplica
los tres juicios de `eval_generation`: correccion, relevancia y fidelidad (con
contradicciones). Las abstenciones (`refused`) se tratan igual que en la evaluacion:
incorrectas, no relevantes y sin fidelidad.

El resultado va a `results/judge_<modelo>.jsonl`, una fila por pregunta. Si el
fichero ya existe, continua con las preguntas que faltan (util en Colab).

Uso (desde `Hito2/`):

    # juez en el servidor UC3M (clave en la variable de entorno UC3M_LLM_KEY)
    python -m rag.rejudge --model qwen3:8b --url https://yiyuan.tsc.uc3m.es --key-env UC3M_LLM_KEY

    # juez de otra familia con Ollama local (p. ej. en Colab con GPU)
    python -m rag.rejudge --model gemma3:12b --url http://localhost:11434
"""

from __future__ import annotations

import argparse
import json
import os
import pathlib
import re
import time

from .chatbot import format_context
from .eval_generation import judge_answer
from .llm import LLMClient

ROOT = pathlib.Path(__file__).resolve().parents[2]
DEFAULT_INPUT = ROOT / "Hito2/results/generation_answerable.jsonl"
DEFAULT_CORPUS = ROOT / "Hito1/data/corpus_foodcom.jsonl"
DEFAULT_OUT_DIR = ROOT / "Hito2/results"
# Los resultados generados antes de guardar `max_words_per_doc` en cada fila usaban 350.
LEGACY_MAX_WORDS = 350


def model_slug(model: str) -> str:
    """gemma3:12b -> gemma3-12b (nombre de fichero valido tambien en Windows)."""
    return re.sub(r"[^a-zA-Z0-9.]+", "-", model).strip("-").lower()


def load_jsonl(path) -> list[dict]:
    with open(path, encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def rejudge(rows: list[dict], doc_texts: dict[str, str], judge, judge_model: str,
            max_words: int = LEGACY_MAX_WORDS, done: set[str] | None = None, out_file=None,
            verbose: bool = True) -> list[dict]:
    """Juzga cada fila con `judge`. `max_words` solo se usa si la fila no guarda el
    `max_words_per_doc` con el que se genero. Si se pasa `out_file`, escribe cada
    fila al terminarla (para poder continuar si se corta)."""
    done = done or set()
    out = []
    todo = [r for r in rows if r["id"] not in done]
    t0 = time.perf_counter()
    for i, r in enumerate(todo, 1):
        context = format_context(r["context_ids"], doc_texts, r.get("max_words_per_doc", max_words))
        verdict = judge_answer(judge, r["question"], r["reference"], r["raw_answer"], context, r["refused"])
        row = {"id": r["id"], "lang": r["lang"], "refused": r["refused"], "judge_model": judge_model, **verdict}
        out.append(row)
        if out_file is not None:
            out_file.write(json.dumps(row, ensure_ascii=False) + "\n")
            out_file.flush()
        if verbose:
            print(f"[{i}/{len(todo)}] {r['id']}: correccion={row['correctness']} relevante={row['relevant']} "
                  f"fidelidad={row['faithfulness']} contradicciones={row['contradictions']} "
                  f"({time.perf_counter() - t0:.0f} s)", flush=True)
    return out


def main(argv=None) -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--model", required=True, help="modelo juez (p. ej. qwen3:8b, gemma3:12b)")
    ap.add_argument("--url", default="http://localhost:11434", help="URL de la API de Ollama")
    ap.add_argument("--key-env", default=None, help="variable de entorno con la clave (UC3M_LLM_KEY)")
    ap.add_argument("--input", default=str(DEFAULT_INPUT))
    ap.add_argument("--corpus", default=str(DEFAULT_CORPUS))
    ap.add_argument("--out", default=None, help="por defecto results/judge_<modelo>.jsonl")
    ap.add_argument("--max-words", type=int, default=LEGACY_MAX_WORDS,
                    help="palabras por receta en el contexto, solo para filas que no lo guardan")
    ap.add_argument("--num-ctx", type=int, default=8192, help="contexto del juez (el prompt lleva 5 recetas)")
    ap.add_argument("--timeout", type=int, default=600)
    ap.add_argument("--limit", type=int, default=None, help="juzgar solo las N primeras (prueba)")
    args = ap.parse_args(argv)

    api_key = None
    if args.key_env:
        api_key = os.environ.get(args.key_env)
        if not api_key:
            raise SystemExit(f"Falta la variable de entorno {args.key_env}")

    rows = load_jsonl(args.input)[: args.limit]
    doc_texts = {d["doc_id"]: d["text"] for d in load_jsonl(args.corpus)}
    out_path = pathlib.Path(args.out or DEFAULT_OUT_DIR / f"judge_{model_slug(args.model)}.jsonl")
    done = {r["id"] for r in load_jsonl(out_path)} if out_path.exists() else set()
    if done:
        print(f"{out_path.name}: {len(done)} ya juzgadas, se continua con el resto")

    judge = LLMClient(model=args.model, base_url=args.url, api_key=api_key, temperature=0.0,
                      num_ctx=args.num_ctx, timeout=args.timeout)
    with open(out_path, "a", encoding="utf-8") as f:
        rejudge(rows, doc_texts, judge, args.model, args.max_words, done, out_file=f)
    print(f"Guardado en {out_path}")


if __name__ == "__main__":
    main()
