"""Configuration management commands for the UniFi CLI."""

from __future__ import annotations

import keyring
import typer
from rich.console import Console
from rich.table import Table

from unifi.config import (
    KEYRING_SERVICE,
    KEYRING_USERNAME,
    get_api_key,
    load_config,
    save_config,
)


config_app = typer.Typer(help="Manage local unifi-cli configuration.")
console = Console()


def _mask_key(api_key: str) -> str:
    if len(api_key) <= 4:
        return "*" * len(api_key)
    return f"{'*' * (len(api_key) - 4)}{api_key[-4:]}"


@config_app.command("show")
def show() -> None:
    """Show current configuration (masked API key)."""
    config = load_config()

    try:
        api_key = get_api_key()
        key_display = _mask_key(api_key)
    except RuntimeError:
        key_display = "(not set)"

    table = Table(title="UniFi CLI Configuration", show_header=False)
    table.add_column("Key", style="cyan")
    table.add_column("Value")
    table.add_row("host", str(config.get("host") or "(not set)"))
    table.add_row("port", str(config.get("port", 443)))
    table.add_row("site", str(config.get("site", "default")))
    table.add_row("api_key", key_display)

    console.print(table)


@config_app.command("set-host")
def set_host(host: str) -> None:
    """Set the UniFi controller host."""
    save_config({"host": host.strip()})
    typer.echo(f"Saved host: {host.strip()}")


@config_app.command("set-port")
def set_port(port: int = 443) -> None:
    """Set the UniFi controller port (default: 443)."""
    save_config({"port": int(port)})
    typer.echo(f"Saved port: {int(port)}")


@config_app.command("set-key")
def set_key() -> None:
    """Prompt for and store UniFi API key in keyring."""
    api_key = typer.prompt("UniFi API key", hide_input=True, confirmation_prompt=True)
    keyring.set_password(KEYRING_SERVICE, KEYRING_USERNAME, api_key.strip())
    typer.echo("API key saved to keyring.")
