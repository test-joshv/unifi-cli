"""Pydantic model for UniFi devices."""

from datetime import datetime
from typing import Literal
from pydantic import BaseModel, Field


class Device(BaseModel):
    """Represents a UniFi device (AP, Gateway, Switch, etc.).
    
    Attributes:
        id: Unique identifier for the device.
        type: The type of device (ap, gateway, switch, etc.).
        name: Human-readable name of the device.
        mac: MAC address of the device.
        ip: IP address of the device.
        site_id: ID of the site this device belongs to.
        adoptable: Whether the device is available for adoption.
        adopted: Whether the device has been adopted.
        uplink: Uplink information if applicable.
        stats: Current statistics for the device.
    """
    
    id: str = Field(..., description="Unique identifier for the device")
    type: Literal[
        "ac", "uap", "usw", "ugw", "udm", "upro", "unvr", "unknown"
    ] = Field(..., description="Type of UniFi device")
    name: str = Field(default="", description="Human-readable name of the device")
    mac: str = Field(..., description="MAC address of the device")
    ip: str = Field(..., description="IP address of the device")
    site_id: str = Field(default="default", description="ID of the site this device belongs to")
    
    # Adoption status
    adoptable: bool = Field(default=False, description="Whether the device is available for adoption")
    adopted: bool = Field(default=True, description="Whether the device has been adopted")
    
    # Optional fields
    version: str | None = Field(default=None, description="Firmware version")
    model: str | None = Field(default=None, description="Device model number")
    uplink: dict | None = Field(default=None, description="Uplink information")
    stats: dict | None = Field(default=None, description="Current statistics")
    
    # Timestamps
    last_seen: datetime | None = Field(default=None, description="Last seen timestamp")
