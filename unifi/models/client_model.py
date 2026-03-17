"""Pydantic model for UniFi clients (network devices/users)."""

from datetime import datetime
from pydantic import BaseModel, Field


class Client(BaseModel):
    """Represents a client connected to the UniFi network.
    
    This can be any device that connects to the network including:
    - Laptops, phones, tablets
    - IoT devices
    - Printers and other peripherals
    
    Attributes:
        id: Unique identifier for the client.
        mac: MAC address of the client device.
        hostname: Hostname of the client (if available).
        ip: Current IP address assigned to the client.
        site_id: ID of the site this client is connected to.
        is_guest: Whether this is a guest client.
        ssid: The SSID the client is connected to.
    """
    
    id: str = Field(..., description="Unique identifier for the client")
    mac: str = Field(..., description="MAC address of the client device")
    hostname: str | None = Field(default=None, description="Hostname of the client (if available)")
    ip: str | None = Field(default=None, description="Current IP address assigned to the client")
    site_id: str = Field(default="default", description="ID of the site this client is connected to")
    
    # Connection info
    is_guest: bool = Field(default=False, description="Whether this is a guest client")
    ssid: str | None = Field(default=None, description="The SSID the client is connected to")
    ap_mac: str | None = Field(default=None, description="MAC of the AP the client is associated with")
    
    # Status
    is_wired: bool = Field(default=False, description="Whether the connection is wired")
    is_online: bool = Field(default=True, description="Whether the client is currently online")
    
    # Optional metadata
    name: str | None = Field(default=None, description="User-assigned name for the client")
    user_attr_hidden_id: bool = Field(default=False, description="Whether this client is hidden")
    
    # Timestamps
    first_seen: datetime | None = Field(default=None, description="First seen timestamp")
    last_seen: datetime | None = Field(default=None, description="Last seen timestamp")
