"""Network management commands for the UniFi CLI."""

import typer
from rich.table import Table


networks_app = typer.Typer()


@networks_app.command()
def list_networks():
    """List all available networks."""
    table = Table(title="Available Networks")
    table.add_column("ID")
    table.add_column("Name")
    table.add_column("VLAN")
    table.add_column("Description")
    
    # Implementation will fetch networks and populate table
    pass


@networks_app.command()
def show_network(network_id: str):
    """Show detailed information about a specific network.
    
    Args:
        network_id: The ID of the network to show.
    """
    pass
