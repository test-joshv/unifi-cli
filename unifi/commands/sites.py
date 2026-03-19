"""Site management commands for the UniFi CLI."""

from __future__ import annotations

import typer
from rich.console import Console
from rich.table import Table

from unifi.client import UniFiAuthError, UniFiConnectionError
from unifi.commands._common import build_client


sites_app = typer.Typer(help="Manage UniFi sites.")
console = Console()


@sites_app.command("list")
def list_sites() -> None:
    """List all available sites."""
    try:
        client, _ = build_client()
    except (RuntimeError, typer.BadParameter) as exc:
        typer.secho(str(exc), fg=typer.colors.RED)
        raise typer.Exit(code=1)

    try:
        sites = client.get_sites()
    except (UniFiAuthError, UniFiConnectionError) as exc:
        typer.secho(str(exc), fg=typer.colors.RED)
        raise typer.Exit(code=1)
    finally:
        client.close()

    table = Table(title="Available Sites")
    table.add_column("ID", style="cyan")
    table.add_column("Name", style="green")
    table.add_column("Description")

    for site in sites:
        table.add_row(site.id, site.name, site.desc or "")

    console.print(table)
