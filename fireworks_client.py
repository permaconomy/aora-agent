import httpx
from typing import Optional

from settings import settings


class FireworksClient:
    def __init__(self):
        self.base_url = settings.fireworks_base_url.rstrip("/")
        self.api_key = settings.fireworks_api_key.strip()
        self.headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
        }

    def list_models(self):
        """Ask Fireworks what models are available."""
        try:
            resp = httpx.get(
                f"{self.base_url}/models",
                headers=self.headers,
                timeout=10,
            )
            resp.raise_for_status()
            data = resp.json()
            return [m["id"] for m in data.get("data", [])]
        except Exception as e:
            print(f"[ERROR] Could not list models: {e}")
            return []

    def infer(self, model: str, prompt: str, max_tokens: int = 1024):
        """Send a prompt to a specific model and get the response."""
        try:
            resp = httpx.post(
                f"{self.base_url}/chat/completions",
                headers=self.headers,
                json={
                    "model": model,
                    "messages": [{"role": "user", "content": prompt}],
                    "max_tokens": max_tokens,
                },
                timeout=60,
            )
            resp.raise_for_status()
            data = resp.json()
            return data["choices"][0]["message"]["content"]
        except Exception as e:
            print(f"[ERROR] Inference failed for {model}: {e}")
            return None
