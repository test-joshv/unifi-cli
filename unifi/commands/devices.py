"""Device management commands for the UniFi CLI."""

import typer
from rich.table import Table


devices_app = typer.Typer()


@devices_app.command()
def list_devices(site: str = "default"):
    """List all devices in a site.
    
    Args:
        site: The site to query (defaults to 'default').
    """
    table = Table(title=f"Devices in {site}")
    table.add_column("ID")
    table.add_column("Type")
    table.add_column("Name")
    table.add_column("MAC")
    table.add_column("IP")
    
    # Implementation will fetch devices and populate table
    pass


@devices_app.command()
def show_device(device_id: str, site: str = "default"):
    """Show detailed information about a specific device.
    
    Args:
        device_id: The ID of the device to show.
        site: The site where the device is located (defaults to 'default').
    """
    pass


@devices_app.command()
def adopt_device(mac: str, site: str = "default"):
    """Adopt a new device into the network.
    
    Args:
        mac: The MAC address of the device to adopt.
        site: The site to adopt the device into (defaults to 'default').
    """
    pass


@devices_app.command()
def protect_device(device_id: str, site: str = "default"):
    """Protect a device from being deleted or reconfigured.
    
    Args:
        device_id: The ID of the device to protect.
        site: The site where the device is located (defaults to 'default').
    """
    pass
