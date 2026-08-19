"""Frame extraction from videos using OpenCV."""
import cv2
import numpy as np

class FrameExtractor:
    def extract(self, video_path, strategy='uniform_sampling', frame_count=20, interval=2.0):
        cap = cv2.VideoCapture(str(video_path))
        if not cap.isOpened():
            raise ValueError(f'Cannot open: {video_path}')
        fps = cap.get(cv2.CAP_PROP_FPS)
        total = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        if strategy == 'uniform_sampling':
            frames = self._uniform(cap, frame_count, total, fps)
        else:
            frames = self._interval(cap, interval, fps, total)
        cap.release()
        return frames

    def _uniform(self, cap, count, total, fps):
        frames = []
        if total <= 0 or count <= 0:
            return frames
        step = max(1, total // count)
        for i in range(0, total, step):
            cap.set(cv2.CAP_PROP_POS_FRAMES, i)
            ret, frame = cap.read()
            if ret:
                ts = i / fps if fps > 0 else 0
                frames.append((ts, frame))
            if len(frames) >= count:
                break
        return frames

    def _interval(self, cap, interval, fps, total):
        frames = []
        step = int(fps * interval) if fps > 0 else 30
        for i in range(0, total, step):
            cap.set(cv2.CAP_PROP_POS_FRAMES, i)
            ret, frame = cap.read()
            if ret:
                ts = i / fps if fps > 0 else 0
                frames.append((ts, frame))
        return frames
