"""Configuration management command."""
import click
from visionforge.config.settings import config_manager, ConfigError
from rich.console import Console
from rich.table import Table


@click.group()
def config():
    """Configure default settings."""
    pass


@config.command()
@click.argument("key")
@click.argument("value")
def set(key, value):
    """Set a configuration value."""
    try:
        config_manager.set(key, value)
        click.echo(f"Set {key} = {value}")
    except Exception as e:
        click.echo(f"Error: {e}", err=True)


@config.command()
@click.argument("key", required=False)
def get(key):
    """Get a configuration value."""
    if key:
        click.echo(f"{key}: {config_manager.get(key, 'not set')}")
    else:
        console = Console()
        table = Table(show_header=True)
        table.add_column("Key")
        table.add_column("Value")
        for k in config_manager.keys():
            table.add_row(k, str(config_manager.get(k)))
        console.print(table)


@config.command()
@click.argument("key", required=False)
def reset(key):
    """Reset config to defaults."""
    config_manager.reset(key)
    click.echo("Config reset to defaults.")