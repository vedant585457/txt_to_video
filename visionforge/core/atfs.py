"""
Adaptive Temporal Frame Sampling (ATFS) Algorithm.
Core intelligence for sampling frames based on content complexity.
"""
import base64
import logging
import time
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional, Tuple, Union

import cv2
import numpy as np

from visionforge.core.deduplicator import FrameDeduplicator
from visionforge.core.frame_extractor import FrameExtractor
from visionforge.core.scene_detector import SceneDetector
from visionforge.utils.media_analyzer import MediaAnalyzer

logger = logging.getLogger(__name__)


class ATFSResult:
    """Result of an ATFS analysis."""
    def __init__(self):
        self.frame_analyses = []
        self.segment_analyses = []
        self.video_summary = ""
        self.metadata = {}
        self.total_frames_analyzed = 0
        self.sampling_strategy = "uniform"
        self.processing_time = 0.0

    def to_dict(self):
        """Convert result to dictionary for formatting."""
        return {
            "frame_analyses": self.frame_analyses,
            "segment_analyses": self.segment_analyses,
            "analysis": self.video_summary,
            "video_summary": self.video_summary,
            "metadata": self.metadata,
            "total_frames_analyzed": self.total_frames_analyzed,
            "sampling_strategy": self.sampling_strategy,
            "processing_time": self.processing_time,
        }


class AdaptiveTemporalFrameSampling:
    def __init__(self, model_callback=None, cache=None, progress_callback=None):
        self.model_callback = model_callback
        self.cache = cache
        self.progress_callback = progress_callback
        self.deduplicator = FrameDeduplicator()
        self.scene_detector = SceneDetector()
        self.frame_extractor = FrameExtractor()

    def analyze_video(self, video_path, prompt="Describe this scene.",
                      mode="standard", user_budget=None, custom_interval=None):
        start = time.time()
        result = ATFSResult()
        self._report(0, "Analyzing video metadata...")
        metadata = MediaAnalyzer.analyze_video(video_path)
        result.metadata = metadata
        self._report(15, f"Video: {metadata['duration_seconds']:.1f}s")

        complexity = MediaAnalyzer.estimate_complexity(metadata)
        budget = MediaAnalyzer.calculate_frame_budget(
            metadata, mode=mode, user_budget=user_budget,
            complexity=complexity)
        self._report(30, f"Frame budget: {budget}")

        strategy = self._choose_strategy(complexity, mode)
        result.sampling_strategy = strategy
        self._report(40, f"Strategy: {strategy}")

        interval = custom_interval or self._get_interval(mode)
        frames = self.frame_extractor.extract(
            video_path, strategy=strategy,
            frame_count=budget, interval=interval)
        self._report(55, f"Extracted {len(frames)} frames")

        frames = self.deduplicator.deduplicate(frames)
        result.total_frames_analyzed = len(frames)
        self._report(65, f"After dedup: {len(frames)}")

        if self.model_callback and frames:
            batches = [frames[i:i+8] for i in range(0, len(frames), 8)]
            for i, batch in enumerate(batches):
                pct = 65 + int((i / len(batches)) * 30)
                self._report(pct, f"Batch {i+1}/{len(batches)}")
                analysis = self._analyze_batch(batch, prompt, metadata)
                result.frame_analyses.append(analysis)

        result.processing_time = time.time() - start
        self._report(100, "Complete")
        return result

    def _choose_strategy(self, complexity, mode):
        if mode == "quick":
            return "uniform_sampling"
        if complexity == "rapid_changes":
            return "scene_change_detection"
        return "uniform_sampling"

    def _get_interval(self, mode):
        from visionforge.config.settings import config_manager
        return float(config_manager.processing_modes.get(mode, 2))

    def _analyze_batch(self, batch, prompt, metadata):
        if not self.model_callback:
            return {"analysis": "No model"}
        encoded = []
        timestamps = []
        for ts, frame in batch:
            _, buf = cv2.imencode('.jpg', frame, [int(cv2.IMWRITE_JPEG_QUALITY), 85])
            encoded.append(base64.b64encode(buf).decode('utf-8'))
            timestamps.append(ts)
        response = self.model_callback(
            prompt=f"{prompt}\nAnalyze these {len(timestamps)} frames.",
            images=encoded)
        return {"timestamps": timestamps, "analysis": response}

    def _report(self, pct, msg):
        if self.progress_callback:
            self.progress_callback(pct, msg)
