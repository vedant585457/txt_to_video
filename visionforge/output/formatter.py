"""Output formatting for VisionForge results."""
import json
from datetime import datetime
from typing import Any, Dict, List, Optional


class Formatter:
    """Base formatter for analysis results."""

    @staticmethod
    def _ensure_dict(result):
        """Convert ATFSResult to dict if needed."""
        if hasattr(result, 'to_dict'):
            return result.to_dict()
        return result

    @staticmethod
    def format(result, output_format="text"):
        result = Formatter._ensure_dict(result)
        if output_format == "json":
            return JSONExporter.export(result)
        elif output_format == "markdown":
            return MarkdownFormatter.format(result)
        else:
            return Formatter._text(result)

    @staticmethod
    def _text(result):
        result = Formatter._ensure_dict(result)
        lines = []
        lines.append("=== VisionForge Analysis ===")
        metadata = result.get("metadata", {})
        if metadata:
            lines.append(f"File: {metadata.get('file_format', 'N/A')}")
            lines.append(f"Duration: {metadata.get('duration_seconds', 'N/A')}s")
            lines.append(f"Resolution: {metadata.get('width', '?')}x{metadata.get('height', '?')}")
            lines.append("")
        analysis = result.get("analysis") or result.get("video_summary") or ""
        if analysis:
            lines.append("Result:")
            lines.append(analysis)
        frames = result.get("total_frames_analyzed", 0)
        if frames:
            lines.append(f"Frames analyzed: {frames}")
        strategy = result.get("sampling_strategy", "")
        if strategy:
            lines.append(f"Sampling strategy: {strategy}")
        ptime = result.get("processing_time", 0)
        if ptime:
            lines.append(f"Processing time: {ptime:.2f}s")
        frame_analyses = result.get("frame_analyses", [])
        for i, fa in enumerate(frame_analyses):
            analysis_text = fa.get("analysis", "") if isinstance(fa, dict) else str(fa)
            if analysis_text:
                lines.append(f"\n--- Batch {i+1} ---")
                lines.append(analysis_text[:500])
        return "\n".join(lines)


class MarkdownFormatter:
    """Format results as Markdown."""

    @staticmethod
    def format(result):
        if hasattr(result, 'to_dict'):
            result = result.to_dict()
        md = []
        md.append("# VisionForge Analysis Report")
        md.append("")
        md.append(f"**Generated:** {datetime.now().isoformat()}")
        md.append("")

        metadata = result.get("metadata", {})
        if metadata:
            md.append("## Media Information")
            md.append("")
            for k, v in metadata.items():
                md.append(f"- **{k}:** {v}")
            md.append("")

        analysis = result.get("analysis", "")
        if analysis:
            md.append("## Analysis")
            md.append("")
            md.append(analysis)
            md.append("")

        frame_analyses = result.get("frame_analyses", [])
        if frame_analyses:
            md.append(" ## Frame Analysis")
            md.append("")
            for i, fa in enumerate(frame_analyses):
                md.append(f"### Batch {i+1}")
                md.append(f"")
                md.append(fa.get("analysis", ""))
                md.append("")

        md.append("---")
        md.append(f"*VisionForge v1.0.0*")
        return "\n".join(md)


class JSONExporter:
    """Export results as JSON."""

    @staticmethod
    def export(result, indent=2):
        if hasattr(result, 'to_dict'):
            result = result.to_dict()
        return json.dumps(result, indent=indent, default=str)

    @staticmethod
    def export_to_file(result, file_path):
        with open(file_path, "w") as f:
            json.dump(result, f, indent=2, default=str)
