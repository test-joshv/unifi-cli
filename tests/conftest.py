"""Shared test fixtures for unifi-cli."""

from __future__ import annotations

import pytest
from typer.testing import CliRunner


@pytest.fixture
def runner() -> CliRunner:
    return CliRunner()


@pytest.fixture
def configured_env(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("UNIFI_HOST", "unifi.local")
    monkeypatch.setenv("UNIFI_API_KEY", "test-api-key")
    monkeypatch.setenv("UNIFI_SITE", "default")


@pytest.fixture
def base_api_url() -> str:
    return "https://unifi.local/proxy/network/api"


@pytest.fixture
def sample_site_response() -> dict:
    return {
        "meta": {"rc": "ok"},
        "data": [
            {"_id": "default", "name": "default", "desc": "Default Site"},
            {"_id": "lab", "name": "lab", "desc": "Lab Site"},
        ],
    }


@pytest.fixture
def sample_device_response() -> dict:
    return {
        "meta": {"rc": "ok"},
        "data": [
            {
                "_id": "dev-1",
                "name": "Core Switch",
                "mac": "00:11:22:33:44:55",
                "ip": "192.168.1.2",
                "type": "usw-lite-8-poe",
                "state": 1,
                "uptime": 86400,
                "version": "7.0.104",
            },
            {
                "_id": "dev-2",
                "name": "Office AP",
                "mac": "66:77:88:99:AA:BB",
                "ip": "192.168.1.3",
                "type": "u6-pro",
                "state": 1,
                "uptime": 43200,
                "version": "7.0.104",
            },
        ],
    }


@pytest.fixture
def sample_client_response() -> dict:
    return {
        "meta": {"rc": "ok"},
        "data": [
            {
                "_id": "cli-1",
                "hostname": "macbook-pro",
                "name": "MacBook Pro",
                "mac": "AA:BB:CC:DD:EE:FF",
                "ip": "192.168.1.100",
                "oui": "Apple",
                "signal": -51,
                "uptime": 5400,
                "is_wired": False,
                "ssid": "OfficeWiFi",
                "network": "LAN",
                "last_seen": 1710000000,
            },
            {
                "_id": "cli-2",
                "hostname": "nas",
                "mac": "11:22:33:44:55:66",
                "ip": "192.168.1.50",
                "oui": "Synology",
                "is_wired": True,
                "network": "LAN",
                "last_seen": 1710000100,
            },
        ],
    }
