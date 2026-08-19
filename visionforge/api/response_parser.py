"""Response parser for Ollama API responses."""
import json
from typing import Any, Dict, List, Optional


class ResponseParser:
    """Parse and extract structured data from Ollama responses."""

    @staticmethod
    def parse_chat_response(response):
        if not response:
            return {"content": "", "error": "Empty response"}
        return {
            "content": response.get("message", {}).get("content", ""),
            "model": response.get("model", ""),
            "done": response.get("done", True),
        }

    @staticmethod
    def parse_generate_response(response):
        if not response:
            return {"content": "", "error": "Empty response"}
        return {
            "content": response.get("response", ""),
            "model": response.get("model", ""),
            "done": response.get("done", True),
        }

    @staticmethod
    def extract_json(text):
        try:
            return json.loads(text)
        except json.JSONDecodeError:
            import re
            match = re.search(r'\{.*\}', text, re.DOTALL)
            if match:
                try:
                    return json.loads(match.group())
                except json.JSONDecodeError:
                    pass
            return {"raw": text}

    @staticmethod
    def models_to_list(models):
        return [m.get("name", "unknown") for m in models]
