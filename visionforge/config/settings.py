"""Configuration management for VisionForge."""
import json
from pathlib import Path

CONFIG_DIR = Path.home() / ".visionforge"
CONFIG_FILE = CONFIG_DIR / "config.json"

DEFAULT_CONFIG = {
    "default_model": "llava:13b",
    "default_mode": "standard",
    "default_output": "text",
    "ollama_host": "http://localhost:11434",
    "temperature": 0.7,
    "top_p": 0.9,
    "num_predict": 2048,
    "stream": False,
    "cache_enabled": True,
    "cache_ttl_days": 7,
    "max_images_per_request": 8,
    "frame_budget_cap": 100,
    "retry_max_attempts": 3,
    "retry_backoff_factor": 2.0,
    "favourite_models": ["llava:13b", "gemma4", "moondream"],
}

class ConfigError(Exception):
    pass

class ConfigManager:
    def __init__(self):
        self._config = {}
        self._load()

    def _load(self):
        self._config = dict(DEFAULT_CONFIG)
        if CONFIG_FILE.exists():
            try:
                with open(CONFIG_FILE) as f:
                    self._config.update(json.load(f))
            except (json.JSONDecodeError, OSError):
                pass

    def _save(self):
        CONFIG_DIR.mkdir(parents=True, exist_ok=True)
        with open(CONFIG_FILE, "w") as f:
            json.dump(self._config, f, indent=2)

    def get(self, key, default=None):
        return self._config.get(key, default)

    def set(self, key, value):
        self._config[key] = value
        self._save()

    def reset(self, key=None):
        if key is None:
            self._config = dict(DEFAULT_CONFIG)
        elif key in DEFAULT_CONFIG:
            self._config[key] = DEFAULT_CONFIG[key]
        else:
            raise ConfigError(f"Unknown key: {key}")
        self._save()

    def keys(self):
        return list(self._config.keys())

    def as_dict(self):
        return dict(self._config)

    @property
    def all_models(self):
        return [
            {"name": "gemma4", "size": "4B", "best_for": "General"},
            {"name": "llava:13b", "size": "13B", "best_for": "Detailed"},
            {"name": "llava:34b", "size": "34B", "best_for": "Maximum"},
            {"name": "moondream", "size": "1.6B", "best_for": "Lightweight"},
        ]

    @property
    def complexity_factors(self):
        return {"static_scene": 0.1, "normal": 0.3, "high_motion": 0.5, "rapid_changes": 0.8}

    @property
    def processing_modes(self):
        return {"quick": 5, "standard": 2, "detailed": 1, "custom": 0}

config_manager = ConfigManager()
