"""Pydantic model for UniFi sites."""

from pydantic import BaseModel, Field


class Site(BaseModel):
    """Represents a UniFi site (network location).
    
    A site in UniFi represents a physical location or logical grouping
    of devices and clients. Most installations have a single "default" site,
    but larger deployments may have multiple sites.
    
    Attributes:
        id: Unique identifier for the site.
        name: Human-readable name of the site.
        desc: Optional description of the site.
    """
    
    id: str = Field(..., description="Unique identifier for the site")
    name: str = Field(..., description="Human-readable name of the site")
    desc: str | None = Field(default=None, description="Optional description of the site")
