import os
from typing import Optional

import requests


class LocalLLM:
    """
    Local LLM client using Ollama.
    No paid API key is required.
    """

    def __init__(
        self,
        model: Optional[str] = None,
        base_url: Optional[str] = None
    ):
        self.model = model or os.getenv(
            "OLLAMA_MODEL",
            "llama3.2:1b"
        )

        self.base_url = (
            base_url
            or os.getenv(
                "OLLAMA_BASE_URL",
                "http://localhost:11434"
            )
        ).rstrip("/")

    def generate(self, prompt: str) -> str:
        """Generate a response using a locally running Ollama model."""

        if not prompt or not prompt.strip():
            raise ValueError("Prompt cannot be empty.")

        endpoint = f"{self.base_url}/api/generate"

        payload = {
            "model": self.model,
            "prompt": prompt,
            "stream": False
        }

        try:
            response = requests.post(
                endpoint,
                json=payload,
                timeout=120
            )

            response.raise_for_status()

            result = response.json()

            generated_text = result.get("response", "").strip()

            if not generated_text:
                raise RuntimeError(
                    "The local LLM returned an empty response."
                )

            return generated_text

        except requests.exceptions.ConnectionError as error:
            raise RuntimeError(
                "Ollama is not running or is not reachable. "
                "Start Ollama and try again."
            ) from error

        except requests.exceptions.Timeout as error:
            raise RuntimeError(
                "The local LLM request timed out."
            ) from error


local_llm = LocalLLM()


def generate_ai_response(prompt: str) -> str:
    """Public function for local LLM response generation."""
    return local_llm.generate(prompt)
  
