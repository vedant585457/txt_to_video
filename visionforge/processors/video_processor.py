"""Video analysis processor using ATFS algorithm."""
from visionforge.core.atfs import AdaptiveTemporalFrameSampling


class VideoProcessor:
    """Process and analyze videos frame by frame."""

    def __init__(self, ollama_client, cache=None):
        self.client = ollama_client
        self.atfs = AdaptiveTemporalFrameSampling(
            model_callback=self._model_callback,
            cache=cache,
        )

    def analyze(self, video_path, model="llava:13b",
                prompt="Describe this scene in detail.",
                mode="standard", user_budget=None, custom_interval=None):
        self._model = model
        self._prompt = prompt
        result = self.atfs.analyze_video(
            video_path, prompt=prompt, mode=mode,
            user_budget=user_budget, custom_interval=custom_interval)
        return result

    def _model_callback(self, prompt, images):
        messages = [
            {"role": "user", "content": prompt, "images": images}
        ]
        try:
            response = self.client.chat(self._model, messages)
            return response.get("message", {}).get("content", "")
        except Exception as e:
            return f"[Error: {e}]"

    def analyze_with_summary(self, video_path, model="llava:13b", mode="standard"):
        result = self.analyze(video_path, model=model, mode=mode)
        summaries = []
        for a in result.frame_analyses:
            if isinstance(a, dict):
                summaries.append(a.get("analysis", ""))
        result.video_summary = " ".join(summaries)
        return result
