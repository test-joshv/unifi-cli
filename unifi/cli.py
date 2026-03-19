"""Main Typer application entry point for the UniFi CLI."""

from __future__ import annotations

import typer

from unifi import __version__
from unifi.commands.clients import clients_app
from unifi.commands.config import config_app
from unifi.commands.devices import devices_app
from unifi.commands.sites import sites_app


app = typer.Typer(
    name="unifi",
    help="A command-line interface for managing UniFi Network devices.",
    add_completion=True,
)

app.add_typer(config_app, name="config")
app.add_typer(sites_app, name="sites")
app.add_typer(devices_app, name="devices")
app.add_typer(clients_app, name="clients")


@app.command()
def version() -> None:
    """Show the current version of the UniFi CLI."""
    typer.echo(f"unifi-cli version {__version__}")


if __name__ == "__main__":
    app()
