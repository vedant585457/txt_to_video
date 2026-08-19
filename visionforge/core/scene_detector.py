"""Scene detection using histogram comparison."""
import cv2
import numpy as np

class SceneDetector:
    """Detect scene changes in video."""

    def detect_scenes(self, video_path, threshold=0.5):
        cap = cv2.VideoCapture(str(video_path))
        if not cap.isOpened():
            return []
        scenes = []
        prev_hist = None
        frame_idx = 0
        while True:
            ret, frame = cap.read()
            if not ret:
                break
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            hist = cv2.calcHist([gray], [0], None, [256], [0, 256])
            cv2.normalize(hist, hist)
            hist = hist.flatten()
            if prev_hist is not None:
                diff = cv2.compareHist(hist, prev_hist, cv2.HISTCMP_CHISQR)
                if diff > threshold:
                    scenes.append(frame_idx)
            prev_hist = hist
            frame_idx += 1
        cap.release()
        return scenes
