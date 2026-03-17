"""Main Typer application entry point for the UniFi CLI."""

import typer

app = typer.Typer(
    name="unifi",
    help="A command-line interface for managing UniFi Network devices.",
    add_completion=True,
)


@app.command()
def version():
    """Show the current version of the UniFi CLI."""
    from unifi import __version__
    
    typer.echo(f"unifi-cli version {__version__}")


if __name__ == "__main__":
    app()
