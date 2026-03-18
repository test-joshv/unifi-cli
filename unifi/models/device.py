"""Pydantic model for UniFi devices."""

from __future__ import annotations

from pydantic import BaseModel, ConfigDict, Field


class Device(BaseModel):
    """Represents a UniFi device (AP, gateway, switch, etc.)."""

    model_config = ConfigDict(populate_by_name=True)

    id: str = Field(alias="_id")
    type: str
    name: str | None = None
    mac: str
    ip: str | None = None
    model: str | None = None
    version: str | None = None
    state: int = 0
    uptime: int | None = None
    site_id: str = "default"
    adoptable: bool = False
    adopted: bool = True
    uplink: dict | None = None
    stats: dict | None = None
    last_seen: int | None = None
