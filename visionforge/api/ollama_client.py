"""Ollama API client for communicating with local Ollama instance."""
import base64
import json
import logging
import time
import requests
from typing import Any, Dict, Iterator, List, Optional

logger = logging.getLogger(__name__)


class OllamaError(Exception):
    pass


class OllamaClient:
    """Client for Ollama API communication."""

    def __init__(self, host="http://localhost:11434", timeout=120):
        self.host = host.rstrip("/")
        self.timeout = timeout
        self.session = requests.Session()

    def _post(self, endpoint, data):
        url = f"{self.host}{endpoint}"
        try:
            resp = self.session.post(url, json=data, timeout=self.timeout)
            resp.raise_for_status()
            return resp.json()
        except requests.exceptions.ConnectionError:
            raise OllamaError(f"Cannot connect to Ollama at {self.host}")
        except requests.exceptions.Timeout:
            raise OllamaError(f"Request timed out after {self.timeout}s")
        except requests.exceptions.HTTPError as e:
            raise OllamaError(f"HTTP {e.response.status_code}: {e.response.text}")

    def chat(self, model, messages, stream=False, options=None):
        data = {
            "model": model,
            "messages": messages,
            "stream": stream,
            "options": options or {
                "temperature": 0.7,
                "top_p": 0.9,
                "num_predict": 2048,
            },
        }
        return self._post("/api/chat", data)

    def generate(self, model, prompt, images=None, stream=False, options=None):
        data = {
            "model": model,
            "prompt": prompt,
            "stream": stream,
            "options": options or {}
        }
        if images:
            data["images"] = images
        return self._post("/api/generate", data)

    def list_models(self):
        try:
            resp = self.session.get(f"{self.host}/api/tags", timeout=10)
            resp.raise_for_status()
            return resp.json().get("models", [])
        except Exception:
            return [{"name": "llava:13b"}]

    def check_connection(self):
        try:
            resp = self.session.get(f"{self.host}/", timeout=5)
            return True
        except:
            return False
