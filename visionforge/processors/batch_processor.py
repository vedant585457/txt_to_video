"""Batch processing for multiple files."""
from pathlib import Path
from visionforge.utils.file_validator import FileValidator


class BatchProcessor:
    """Process multiple files in batch mode."""

    def __init__(self, image_processor, video_processor):
        self.image_proc = image_processor
        self.video_proc = video_processor

    def process(self, file_paths, mode="standard", model="llava:13b",
                prompt=None, output="text"):
        images, videos = FileValidator.split_by_type(file_paths)
        results = {"images": [], "videos": []}
        for img in images:
            results["images"].append(
                self.image_proc.analyze(img, model=model,
                    prompt=prompt or "Describe this image in detail."))
        for vid in videos:
            results["videos"].append(
                self.video_proc.analyze(vid, model=model, mode=mode))
        return results
