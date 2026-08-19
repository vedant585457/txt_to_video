"""Image analysis processor."""
import base64
import cv2
from pathlib import Path
from visionforge.utils.media_analyzer import MediaAnalyzer


class ImageProcessor:
    """Process and analyze images using Ollama vision models."""

    def __init__(self, ollama_client):
        self.client = ollama_client

    def analyze(self, image_path, model="llava:13b", prompt="Describe this image in detail."):
        path = Path(image_path)
        metadata = MediaAnalyzer.analyze_image(path)
        encoded = self._encode_image(path)
        response = self.client.chat(model, [
            {"role": "user", "content": prompt, "images": [encoded]}
        ])
        content = response.get("message", {}).get("content", "")
        return {"metadata": metadata, "analysis": content}

    def analyze_with_ocr(self, image_path, model="llava:13b"):
        return self.analyze(image_path, model,
                            prompt="Extract all text visible in this image.")

    def _encode_image(self, path):
        with open(path, "rb") as f:
            return base64.b64encode(f.read()).decode("utf-8")
