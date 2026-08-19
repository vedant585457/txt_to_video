"""Frame deduplication using perceptual hashing."""
import cv2
import numpy as np

class FrameDeduplicator:
    """Remove visually similar frames."""

    def deduplicate(self, frames, threshold=0.95):
        if not frames:
            return frames
        result = [frames[0]]
        for ts, frame in frames[1:]:
            if not self._is_similar(frame, result[-1][1], threshold):
                result.append((ts, frame))
        return result

    def _is_similar(self, frame1, frame2, threshold):
        g1 = cv2.cvtColor(frame1, cv2.COLOR_BGR2GRAY)
        g2 = cv2.cvtColor(frame2, cv2.COLOR_BGR2GRAY)
        r1 = cv2.resize(g1, (8, 8), interpolation=cv2.INTER_AREA)
        r2 = cv2.resize(g2, (8, 8), interpolation=cv2.INTER_AREA)
        h1 = self._phash(r1)
        h2 = self._phash(r2)
        sim = 1.0 - (np.sum(h1 != h2) / 64.0)
        return sim >= threshold

    def _phash(self, img):
        dct = cv2.dct(img.astype(np.float32))
        dct = dct[:8, :8]
        med = np.median(dct[dct != 0])
        return (dct > med).astype(int).flatten()
