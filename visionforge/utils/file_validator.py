"""File validation utilities."""
from pathlib import Path

SUPPORTED_IMAGE_EXTS = {".jpg", ".jpeg", ".png", ".webp", ".bmp", ".gif", ".tiff", ".tif"}
SUPPORTED_VIDEO_EXTS = {".mp4", ".avi", ".mov", ".mkv", ".wmv", ".flv", ".webm"}

class FileValidator:
    @staticmethod
    def get_file_type(file_path):
        ext = Path(file_path).suffix.lower()
        if ext in SUPPORTED_IMAGE_EXTS:
            return "image"
        if ext in SUPPORTED_VIDEO_EXTS:
            return "video"
        return "unsupported"

    @staticmethod
    def validate_file(file_path):
        path = Path(file_path)
        if not path.exists():
            return False, f"File not found: {file_path}"
        if not path.is_file():
            return False, f"Not a file: {file_path}"
        ftype = FileValidator.get_file_type(path)
        if ftype == "unsupported":
            return False, f"Unsupported format: {path.suffix}"
        return True, ftype

    @staticmethod
    def filter_valid_files(paths):
        valid = []
        for p in paths:
            ok, _ = FileValidator.validate_file(p)
            if ok:
                valid.append(Path(p))
        return valid

    @staticmethod
    def split_by_type(paths):
        images = []
        videos = []
        for p in paths:
            path = Path(p)
            ftype = FileValidator.get_file_type(path)
            if ftype == "image":
                images.append(path)
            elif ftype == "video":
                videos.append(path)
        return images, videos
