"""Pydantic model for UniFi networks."""

from pydantic import BaseModel, Field


class Network(BaseModel):
    """Represents a UniFi network (VLAN configuration).
    
    A network in UniFi defines VLAN settings and wireless network configurations.
    Networks can be used to segment traffic and apply different policies to
    different groups of clients or devices.
    
    Attributes:
        id: Unique identifier for the network.
        name: Human-readable name of the network.
        vlan: Optional VLAN ID (1-4094).
        desc: Optional description of the network.
    """
    
    id: str = Field(..., description="Unique identifier for the network")
    name: str = Field(..., description="Human-readable name of the network")
    vlan: int | None = Field(default=None, ge=1, le=4094, description="Optional VLAN ID (1-4094)")
    desc: str | None = Field(default=None, description="Optional description of the network")
