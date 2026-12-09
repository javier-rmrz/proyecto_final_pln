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

        t0 = time.perf_counter()
        resp = requests.post(
            f"{self.base_url}/api/chat",
            json=payload,
            headers=headers,
            timeout=self.timeout,
            verify=verify,
        )
        resp.raise_for_status()
        data = resp.json()
        info = {
            "latency_s": time.perf_counter() - t0,
            "prompt_tokens": data.get("prompt_eval_count"),
            "output_tokens": data.get("eval_count"),
        }
        return data["message"]["content"].strip(), info
