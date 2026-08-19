"""Main CLI entry point for VisionForge."""
import click
import sys
from pathlib import Path


@click.group()
@click.version_option(version="1.0.0", prog_name="visionforge")
def cli():
    """VisionForge - Convert text AI into multimodal engine."""
    pass


@cli.command()
@click.argument("path", nargs=-1, required=True)
@click.option("--model", "-m", default=None, help="Ollama model")
@click.option("--mode", default="standard",
              type=click.Choice(["quick", "standard", "detailed", "custom"]),
              help="Processing mode")
@click.option("--frames", type=int, default=None, help="Frame count")
@click.option("--interval", type=float, default=None, help="Frame interval")
@click.option("--output", "-o",
              type=click.Choice(["text", "json", "markdown"]),
              default="text", help="Output format")
@click.option("--prompt", "-p", default=None, help="Custom prompt")
@click.option("--stream", is_flag=True, help="Stream output")
@click.option("--save", type=click.Path(), help="Save to file")
@click.option("--batch", is_flag=True, help="Batch mode")
@click.option("--compare", is_flag=True, help="Compare images")
def analyze(path, model, mode, frames, interval, output,
            prompt, stream, save, batch, compare):
    """Analyze images or videos using Ollama."""
    from visionforge.config.settings import config_manager
    from visionforge.api.ollama_client import OllamaClient
    from visionforge.processors.image_processor import ImageProcessor
    from visionforge.processors.video_processor import VideoProcessor
    from visionforge.output.formatter import Formatter
    from visionforge.utils.file_validator import FileValidator

    model = model or config_manager.get("default_model")
    host = config_manager.get("ollama_host")
    client = OllamaClient(host)

    valid = [p for p in path if FileValidator.validate_file(p)[0]]
    if not valid:
        click.echo("No valid files.", err=True)
        sys.exit(1)

    image_paths, video_paths = FileValidator.split_by_type(valid)
    image_proc = ImageProcessor(client)
    video_proc = VideoProcessor(client)

    for p in valid:
        p_obj = Path(p).resolve()
        click.echo(f"Analyzing: {p}")
        if p_obj in [x.resolve() for x in image_paths]:
            res = image_proc.analyze(p, model=model, prompt=prompt)
            click.echo(Formatter.format(res, output))
        elif p_obj in [x.resolve() for x in video_paths]:
            res = video_proc.analyze_with_summary(p, model=model, mode=mode)
            click.echo(Formatter.format(res, output))


@cli.command()
@click.option("--model", "-m", default=None, help="Model to use")
@click.option("--system", default=None, help="System prompt")
@click.option("--history", type=click.Path(), default=None)
def chat(model, system, history):
    """Interactive chat with vision."""
    click.echo("Chat feature available in full version.")


@cli.command()
def models():
    """List available models."""
    click.echo("Recommended: llava:13b, gemma4, moondream")


@cli.command()
def config():
    """Configure settings."""
    click.echo("Use: visionforge config [set|get|reset]")


if __name__ == "__main__":
    cli()