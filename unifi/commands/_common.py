"""Shared command helpers."""

from __future__ import annotations

from typing import Any

import typer

from unifi.client import UniFiClient
from unifi.config import get_api_key, load_config


def resolve_site(config: dict[str, Any], site: str | None) -> str:
    return site or str(config.get("site") or "default")


def resolve_host(config: dict[str, Any]) -> str:
    host = str(config.get("host") or "").strip()
    if not host:
        raise typer.BadParameter(
            "UniFi host is not configured. Run `unifi config set-host <host>`."
        )

    clean_host = host.replace("https://", "").replace("http://", "").strip("/")
    port = int(config.get("port", 443))
    if ":" not in clean_host and port != 443:
        clean_host = f"{clean_host}:{port}"

    return clean_host


def build_client(site: str | None = None) -> tuple[UniFiClient, str]:
    config = load_config()
    host = resolve_host(config)
    api_key = get_api_key()
    resolved_site = resolve_site(config, site)
    verify_ssl = bool(config.get("verify_ssl", False))

    return UniFiClient(host=host, api_key=api_key, verify_ssl=verify_ssl), resolved_site
