"""Request builder for Ollama API."""


class RequestBuilder:
    """Build Ollama API request payloads."""

    @staticmethod
    def build_chat_request(model, messages, stream=False, options=None):
        return {
            "model": model,
            "messages": messages,
            "stream": stream,
            "options": options or {},
        }

    @staticmethod
    def build_analysis_request(model, prompt, images=None, stream=False):
        request = {
            "model": model,
            "prompt": prompt,
            "stream": stream,
        }
        if images:
            request["images"] = images
        return request