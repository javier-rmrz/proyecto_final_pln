"""
Cliente minimo para LLMs servidos con la API de Ollama (Hito 2).

Sirve tanto para Ollama local (http://localhost:11434) como para el servidor de la
UC3M (https://yiyuan.tsc.uc3m.es, que exige la cabecera X-API-KEY). Solo se usan
modelos de pesos abiertos (requisito del enunciado).

Se usa la ruta /api/chat (mensaje de sistema + mensaje de usuario) sin streaming.

La clave del servidor de la UC3M NO se guarda en el repositorio: se lee de la
variable de entorno `UC3M_LLM_KEY` (ver `uc3m_key()`).
"""

from __future__ import annotations

import os
import time
from dataclasses import dataclass, field

import requests

LOCAL_URL = "http://localhost:11434"
UC3M_URL = "https://yiyuan.tsc.uc3m.es"


def uc3m_key() -> str:
    """Clave del servidor de LLMs de la UC3M, leida de la variable de entorno."""
    key = os.environ.get("UC3M_LLM_KEY")
    if not key:
        raise RuntimeError(
            "Falta la variable de entorno UC3M_LLM_KEY con la clave del servidor de la UC3M "
            "(PowerShell: $env:UC3M_LLM_KEY = '...'; bash: export UC3M_LLM_KEY=...)."
        )
    return key


@dataclass
class LLMClient:
    model: str = "llama3.1:8b"
    base_url: str = LOCAL_URL
    api_key: str | None = None
    temperature: float = 0.0
    top_p: float = 0.9
    num_ctx: int = 4096
    seed: int = 11235
    timeout: int = 300
    retries: int = 3  # reintentos ante cortes de conexion, timeouts y 5xx/429 (10, 30, 90 s)
    extra_options: dict = field(default_factory=dict)

    def chat(self, system: str, user: str, json_mode: bool = False) -> tuple[str, dict]:
        """Devuelve (texto, info) con info = {latency_s, prompt_tokens, output_tokens}."""
        payload = {
            "model": self.model,
            "messages": [
                {"role": "system", "content": system},
                {"role": "user", "content": user},
            ],
            "stream": False,
            "think": False,  # qwen3: sin razonamiento visible (mas rapido)
            "options": {
                "temperature": self.temperature,
                "top_p": self.top_p,
                "num_ctx": self.num_ctx,
                "seed": self.seed,
                **self.extra_options,
            },
        }
        if json_mode:
            payload["format"] = "json"
        headers = {"Content-Type": "application/json"}
        if self.api_key:
            headers["X-API-KEY"] = self.api_key

        # El servidor de la UC3M usa un certificado que requests no valida (el
        # enunciado usa `curl -k`), asi que con clave de API no se verifica TLS.
        verify = not self.api_key
        if not verify:
            import urllib3

            urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

        # El servidor compartido a veces corta la conexion o responde 5xx/429 cuando esta
        # cargado: se reintenta con espera creciente para que una evaluacion larga no se
        # pierda por una peticion. La latencia es la del intento que funciona.
        for attempt in range(self.retries + 1):
            t0 = time.perf_counter()
            try:
                resp = requests.post(
                    f"{self.base_url}/api/chat",
                    json=payload,
                    headers=headers,
                    timeout=self.timeout,
                    verify=verify,
                )
                if resp.status_code in (429, 500, 502, 503, 504) and attempt < self.retries:
                    raise requests.HTTPError(f"HTTP {resp.status_code}", response=resp)
                resp.raise_for_status()
                break
            except (requests.ConnectionError, requests.Timeout, requests.HTTPError) as err:
                status = getattr(getattr(err, "response", None), "status_code", None)
                retryable = status is None or status in (429, 500, 502, 503, 504)
                if not retryable or attempt == self.retries:
                    raise
                wait = 10 * 3 ** attempt
                print(f"[LLMClient] {self.model}: {err!r}; reintento {attempt + 1}/{self.retries} en {wait} s", flush=True)
                time.sleep(wait)
        data = resp.json()
        info = {
            "latency_s": time.perf_counter() - t0,
            "prompt_tokens": data.get("prompt_eval_count"),
            "output_tokens": data.get("eval_count"),
        }
        return data["message"]["content"].strip(), info
