"""List available models command."""
import click
from rich.console import Console
from rich.table import Table


@click.command()
def models():
    """List available Ollama vision models."""
    from visionforge.config.settings import config_manager
    from visionforge.api.ollama_client import OllamaClient

    console = Console()

    # Show recommended models
    console.print("\n[bold]Recommended Vision Models:[/bold]\n")
    table = Table(show_header=True, header_style="bold")
    table.add_column("Model")
    table.add_column("Size")
    table.add_column("Best For")

    for m in config_manager.all_models:
        table.add_row(m["name"], m["size"], m["best_for"])

    console.print(table)

    # Try to fetch from Ollama
    host = config_manager.get("ollama_host")
    client = OllamaClient(host)
    try:
        available = client.check_connection()
        if available:
            console.print("\n[green]Ollama is running![/green]")
        else:
            console.print("\n[yellow]Ollama not reachable at {host}[/yellow]")
    except Exception:
        console.print(f"\n[yellow]Could not connect to Ollama at {host}[/yellow]")