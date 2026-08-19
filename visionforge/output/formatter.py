"""Output formatting for VisionForge results."""
import json
from datetime import datetime
from typing import Any, Dict, List, Optional


class Formatter:
    """Base formatter for analysis results."""

    @staticmethod
    def format(result, output_format="text"):
        if output_format == "json":
            return JSONExporter.export(result)
        elif output_format == "markdown":
            return MarkdownFormatter.format(result)
        else:
            return Formatter._text(result)

    @staticmethod
    def _text(result):
        lines = []
        lines.append("=== VisionForge Analysis ===")
        lines.append(f"Analysis: {result.get('analysis', 'N/A')}")
        metadata = result.get("metadata", {})
        if metadata:
            lines.append(f"File: {metadata.get('file_format', 'N/A')}")
        return "\n".join(lines)


class MarkdownFormatter:
    """Format results as Markdown."""

    @staticmethod
    def format(result):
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
        return json.dumps(result, indent=indent, default=str)

    @staticmethod
    def export_to_file(result, file_path):
        with open(file_path, "w") as f:
            json.dump(result, f, indent=2, default=str)
