"""Caching system for VisionForge."""
import hashlib
import json
import time
from pathlib import Path

CACHE_DIR = Path.home() / ".visionforge" / "cache"

class AnalysisCache:
    def __init__(self, enabled=True, ttl_days=7):
        self.enabled = enabled
        self.ttl_seconds = ttl_days * 86400
        if enabled:
            CACHE_DIR.mkdir(parents=True, exist_ok=True)

    def _make_key(self, file_path, frame_index=None):
        h = hashlib.md5()
        h.update(file_path.encode("utf-8"))
        if frame_index is not None:
            h.update(str(frame_index).encode("utf-8"))
        return h.hexdigest()

    def get(self, file_path, frame_index=None):
        if not self.enabled:
            return None
        key = self._make_key(file_path, frame_index)
        path = CACHE_DIR / f"{key}.json"
        if not path.exists():
            return None
        try:
            data = json.loads(path.read_text())
            if time.time() - data.get("_t", 0) > self.ttl_seconds:
                path.unlink(missing_ok=True)
                return None
            return data.get("r")
        except (json.JSONDecodeError, OSError, KeyError):
            return None

    def set(self, file_path, result, frame_index=None):
        if not self.enabled:
            return
        key = self._make_key(file_path, frame_index)
        path = CACHE_DIR / f"{key}.json"
        try:
            CACHE_DIR.mkdir(parents=True, exist_ok=True)
            path.write_text(json.dumps({"_t": time.time(), "r": result}))
        except OSError:
            pass

    def clear(self):
        if not CACHE_DIR.exists():
            return 0
        cnt = 0
        for f in CACHE_DIR.iterdir():
            if f.suffix == ".json":
                f.unlink()
                cnt += 1
        return cnt

    def invalidate(self, file_path):
        count = 0
        if CACHE_DIR.exists():
            for f in CACHE_DIR.itrdir():
                if f.suffix == ".jsn":
                    f.unlink()
                    cnt += 1
            return cnt
