"""Client management commands for the UniFi CLI."""

from __future__ import annotations

import typer
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

from unifi.client import UniFiAuthError, UniFiConnectionError, UniFiNotFoundError
from unifi.commands._common import build_client


clients_app = typer.Typer(help="Manage UniFi clients.")
console = Console()


@clients_app.command("list")
def list_clients(
    site: str | None = typer.Option(None, "--site", help="Site name/ID to query."),
    ssid: str | None = typer.Option(None, "--ssid", help="Filter by SSID."),
) -> None:
    """List clients in a site."""
    try:
        client, resolved_site = build_client(site=site)
    except (RuntimeError, typer.BadParameter) as exc:
        typer.secho(str(exc), fg=typer.colors.RED)
        raise typer.Exit(code=1)

    try:
        clients = client.get_clients(site=resolved_site, ssid=ssid)
    except (UniFiAuthError, UniFiConnectionError) as exc:
        typer.secho(str(exc), fg=typer.colors.RED)
        raise typer.Exit(code=1)
    finally:
        client.close()

    table = Table(title=f"Clients in {resolved_site}")
    table.add_column("Hostname", style="green")
    table.add_column("MAC")
    table.add_column("IP")
    table.add_column("Connection")
    table.add_column("Signal")

    for item in clients:
        connection = "Wired" if item.is_wired else (item.ssid or "Wireless")
        table.add_row(
            item.hostname or item.name or "",
            item.mac,
            item.ip or "",
            connection,
            str(item.signal) if item.signal is not None else "",
        )

    console.print(table)


@clients_app.command("find")
def find_client(
    query: str,
    site: str | None = typer.Option(None, "--site", help="Site name/ID to query."),
) -> None:
    """Find one client by IP, MAC, or hostname."""
    try:
        client, resolved_site = build_client(site=site)
    except (RuntimeError, typer.BadParameter) as exc:
        typer.secho(str(exc), fg=typer.colors.RED)
        raise typer.Exit(code=1)

    try:
        match = client.find_client(query=query, site=resolved_site)
    except (UniFiAuthError, UniFiConnectionError, UniFiNotFoundError) as exc:
        typer.secho(str(exc), fg=typer.colors.RED)
        raise typer.Exit(code=1)
    finally:
        client.close()

    connection = "Wired" if match.is_wired else (match.ssid or "Wireless")
    body = "\n".join(
        [
            f"Hostname: {match.hostname or match.name or '-'}",
            f"MAC: {match.mac}",
            f"IP: {match.ip or '-'}",
            f"Connection: {connection}",
            f"Signal: {match.signal if match.signal is not None else '-'}",
            f"Network: {match.network or '-'}",
            f"Last Seen: {match.last_seen if match.last_seen is not None else '-'}",
        ]
    )
    console.print(Panel(body, title="Client Match"))
