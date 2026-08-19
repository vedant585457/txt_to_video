"""Media analysis using OpenCV."""
import cv2
from pathlib import Path

class MediaAnalyzerError(Exception):
    pass

class MediaAnalyzer:
    @staticmethod
    def analyze_image(image_path):
        path = Path(image_path)
        img = cv2.imread(str(path))
        if img is None:
            raise MediaAnalyzerError(f"Cannot read: {image_path}")
        h, w = img.shape[:2]
        c = img.shape[2] if len(img.shape) > 2 else 1
        return {"width": w, "height": h, "channels": c,
                "file_size": path.stat().st_size, "file_format": path.suffix.lower()}

    @staticmethod
    def analyze_video(video_path):
        path = Path(video_path)
        cap = cv2.VideoCapture(str(path))
        if not cap.isOpened():
            raise MediaAnalyzerError(f"Cannot open: {video_path}")
        w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        fps = cap.get(cv2.CAP_PROP_FPS)
        frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        if frames <= 0:
            frames = 0
            while cap.grab():
                frames += 1
        cap.release()
        dur = frames / fps if fps > 0 else 0.0
        return {"width": w, "height": h, "fps": fps,
                "total_frames": frames, "duration_seconds": dur,
                "file_size": path.stat().st_size, "file_format": path.suffix.lower()}

    @staticmethod
    def estimate_complexity(metadata):
        f = metadata.get("fps", 30)
        d = metadata.get("duration_seconds", 0)
        if metadata.get("total_frames", 0) < 30:
            return "static_scene"
        if d <= 0:
            return "normal"
        if f > 45:
            return "rapid_changes"
        if f > 25:
            return "high_motion"
        if f < 10:
            return "static_scene"
        return "normal"

    @staticmethod
    def calculate_frame_budget(metadata, mode="standard", user_budget=None, complexity=None):
        from visionforge.config.settings import config_manager
        dur = metadata.get("duration_seconds", 0)
        fps = metadata.get("fps", 30)
        max_f = config_manager.get("frame_budget_cap", 100)
        if user_budget and user_budget > 0:
            return user_budget
        if complexity is None:
            complexity = MediaAnalyzer.estimate_complexity(metadata)
        factor = config_manager.complexity_factors.get(complexity, 0.3)
        modes = config_manager.processing_modes
        interval = modes.get(mode, 2)
        if interval > 0:
            budget = int(dur * (1.0 / interval) * factor)
        else:
            budget = int(dur * fps * factor)
        lb = 10 if dur > 60 else 5 if dur > 0 else 1
        return min(max(budget, lb), max_f)
