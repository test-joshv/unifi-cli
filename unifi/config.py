"""Configuration loading and credential helpers for unifi-cli."""

from __future__ import annotations

import os
from pathlib import Path
from typing import Any

import keyring
import tomllib

CONFIG_PATH = Path.home() / ".config" / "unifi-cli" / "config.toml"
KEYRING_SERVICE = "unifi-cli"
KEYRING_USERNAME = "api_key"


def _read_file_config() -> dict[str, Any]:
    """Read TOML config from disk, returning an empty dict if missing/invalid."""
    if not CONFIG_PATH.exists():
        return {}

    try:
        with CONFIG_PATH.open("rb") as f:
            loaded = tomllib.load(f)
    except tomllib.TOMLDecodeError:
        return {}

    return loaded if isinstance(loaded, dict) else {}


def _toml_escape(value: str) -> str:
    return value.replace("\\", "\\\\").replace('"', '\\"')


def _to_toml(config: dict[str, Any]) -> str:
    """Serialize a flat dict as TOML key/value lines."""
    lines: list[str] = []
    for key in sorted(config.keys()):
        value = config[key]
        if value is None:
            continue
        if isinstance(value, bool):
            rendered = "true" if value else "false"
        elif isinstance(value, int):
            rendered = str(value)
        else:
            rendered = f'"{_toml_escape(str(value))}"'
        lines.append(f"{key} = {rendered}")
    return "\n".join(lines) + ("\n" if lines else "")


def load_config() -> dict[str, Any]:
    """Load config from disk with environment variable overrides."""
    config = _read_file_config()

    if "port" not in config:
        config["port"] = 443
    if "site" not in config:
        config["site"] = "default"

    if host := os.getenv("UNIFI_HOST"):
        config["host"] = host
    if site := os.getenv("UNIFI_SITE"):
        config["site"] = site
    if api_key := os.getenv("UNIFI_API_KEY"):
        config["api_key"] = api_key

    return config


def save_config(config: dict[str, Any]) -> None:
    """Persist config to ~/.config/unifi-cli/config.toml."""
    disk_config = _read_file_config()
    disk_config.update(config)

    CONFIG_PATH.parent.mkdir(parents=True, exist_ok=True)
    CONFIG_PATH.write_text(_to_toml(disk_config), encoding="utf-8")


def get_api_key() -> str:
    """Get API key from env var first, then keyring."""
    env_key = os.getenv("UNIFI_API_KEY")
    if env_key:
        return env_key

    keyring_key = keyring.get_password(KEYRING_SERVICE, KEYRING_USERNAME)
    if keyring_key:
        return keyring_key

    raise RuntimeError(
        "API key not configured. Set UNIFI_API_KEY or run `unifi config set-key`."
    )
