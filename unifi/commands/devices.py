"""Device management commands for the UniFi CLI."""

from __future__ import annotations

import json

import typer
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

from unifi.client import (
    UniFiAuthError,
    UniFiConnectionError,
    UniFiNotFoundError,
)
from unifi.commands._common import build_client


devices_app = typer.Typer(help="Manage UniFi devices.")
console = Console()


def _yaml_scalar(value: object) -> str:
    if value is None:
        return "null"
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, (int, float)):
        return str(value)
    escaped = str(value).replace("\\", "\\\\").replace('"', '\\"')
    return f'"{escaped}"'


def _to_yaml(rows: list[dict]) -> str:
    if not rows:
        return "[]\n"
    lines: list[str] = []
    for row in rows:
        if not row:
            lines.append("- {}")
            continue
        first = True
        for key, value in row.items():
            if first:
                lines.append(f"- {key}: {_yaml_scalar(value)}")
                first = False
            else:
                lines.append(f"  {key}: {_yaml_scalar(value)}")
    return "\n".join(lines) + "\n"


@devices_app.command("list")
def list_devices(
    site: str | None = typer.Option(None, "--site", help="Site name/ID to query."),
    output: str = typer.Option(
        "table", "--output", help="Output format: table, json, yaml."
    ),
) -> None:
    """List devices in a site."""
    output = output.lower()
    if output not in {"table", "json", "yaml"}:
        typer.secho("Invalid --output. Use: table, json, yaml.", fg=typer.colors.RED)
        raise typer.Exit(code=1)

    try:
        client, resolved_site = build_client(site=site)
    except (RuntimeError, typer.BadParameter) as exc:
        typer.secho(str(exc), fg=typer.colors.RED)
        raise typer.Exit(code=1)

    try:
        devices = client.get_devices(site=resolved_site)
    except (UniFiAuthError, UniFiConnectionError) as exc:
        typer.secho(str(exc), fg=typer.colors.RED)
        raise typer.Exit(code=1)
    finally:
        client.close()

    data = [device.model_dump(by_alias=True) for device in devices]
    if output == "json":
        typer.echo(json.dumps(data, indent=2))
        return

    if output == "yaml":
        typer.echo(_to_yaml(data))
        return

    table = Table(title=f"Devices in {resolved_site}")
    table.add_column("Name", style="green")
    table.add_column("Type", style="cyan")
    table.add_column("MAC")
    table.add_column("IP")
    table.add_column("State")
    table.add_column("Version")

    for device in devices:
        table.add_row(
            device.name or "",
            device.type,
            device.mac,
            device.ip or "",
            str(device.state),
            device.version or "",
        )

    console.print(table)


@devices_app.command("get")
def get_device(
    name_or_mac: str,
    site: str | None = typer.Option(None, "--site", help="Site name/ID to query."),
) -> None:
    """Get details for a single device by name or MAC."""
    try:
        client, resolved_site = build_client(site=site)
    except (RuntimeError, typer.BadParameter) as exc:
        typer.secho(str(exc), fg=typer.colors.RED)
        raise typer.Exit(code=1)

    try:
        device = client.get_device(name_or_mac=name_or_mac, site=resolved_site)
    except (UniFiAuthError, UniFiConnectionError, UniFiNotFoundError) as exc:
        typer.secho(str(exc), fg=typer.colors.RED)
        raise typer.Exit(code=1)
    finally:
        client.close()

    body = "\n".join(
        [
            f"Name: {device.name or '-'}",
            f"Type: {device.type}",
            f"MAC: {device.mac}",
            f"IP: {device.ip or '-'}",
            f"State: {device.state}",
            f"Version: {device.version or '-'}",
            f"Uptime: {device.uptime if device.uptime is not None else '-'}",
            f"ID: {device.id}",
        ]
    )
    console.print(Panel(body, title="Device Details"))


@devices_app.command("restart")
def restart_device(
    name_or_mac: str,
    site: str | None = typer.Option(None, "--site", help="Site name/ID to query."),
) -> None:
    """Restart a device by name or MAC."""
    try:
        client, resolved_site = build_client(site=site)
    except (RuntimeError, typer.BadParameter) as exc:
        typer.secho(str(exc), fg=typer.colors.RED)
        raise typer.Exit(code=1)

    try:
        device = client.get_device(name_or_mac=name_or_mac, site=resolved_site)

        if not typer.confirm(
            f"Restart device {device.name or device.mac} ({device.mac}) in site {resolved_site}?"
        ):
            typer.echo("Cancelled.")
            raise typer.Exit(code=0)

        client.restart_device(mac=device.mac, site=resolved_site)
    except (UniFiAuthError, UniFiConnectionError, UniFiNotFoundError) as exc:
        typer.secho(str(exc), fg=typer.colors.RED)
        raise typer.Exit(code=1)
    finally:
        client.close()

    typer.secho(
        f"Restart command sent for {device.name or device.mac} ({device.mac}).",
        fg=typer.colors.GREEN,
    )
