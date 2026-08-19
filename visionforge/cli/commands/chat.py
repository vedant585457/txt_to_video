"""Interactive chat command."""
import click


@click.command()
@click.option("--model", "-m", default=None, help="Model to use")
@click.option("--system", default=None, help="System prompt")
@click.option("--history", type=click.Path(), help="Load chat history")
def chat(model, system, history):
    """Interactive chat with vision capabilities."""
    from visionforge.config.settings import config_manager
    from visionforge.api.ollama_client import OllamaClient

    model = model or config_manager.get("default_model")
    host = config_manager.get("ollama_host")
    client = OllamaClient(host)

    click.echo(f"Starting chat with {model}...")
    click.echo("Type 'exit' to quit, '/image <path>' to analyze an image.")
    messages = []

    if system:
        messages.append({"role": "system", "content": system})

    while True:
        user_input = click.prompt("You", prompt_suffix="> ")
        if user_input.lower() in ("exit", "quit"):
            break
        if user_input.startswith("/image "):
            img_path = user_input[7:].strip()
            click.echo(f"[Loading image: {img_path}]")
            continue
        messages.append({"role": "user", "content": user_input})
        try:
            response = client.chat(model, messages)
            reply = response.get("message", {}).get("content", "")
            click.echo(f"VisionForge: {reply}")
            messages.append({"role": "assistant", "content": reply})
        except Exception as e:
            click.echo(f"Error: {e}", err=True)