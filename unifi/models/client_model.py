"""Pydantic model for UniFi network clients."""

from __future__ import annotations

from pydantic import BaseModel, ConfigDict, Field


class Client(BaseModel):
    """Represents a client connected to the UniFi network."""

    model_config = ConfigDict(populate_by_name=True)

    id: str = Field(alias="_id")
    hostname: str | None = None
    mac: str
    ip: str | None = None
    oui: str | None = None
    signal: int | None = None
    uptime: int | None = None
    is_wired: bool = False
    ssid: str | None = None
    network: str | None = None
    last_seen: int | None = None
    name: str | None = None
