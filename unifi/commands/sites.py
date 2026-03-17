"""Site management commands for the UniFi CLI."""

import typer
from rich.table import Table


sites_app = typer.Typer()


@sites_app.command()
def list_sites():
    """List all available sites."""
    table = Table(title="Available Sites")
    table.add_column("ID")
    table.add_column("Name")
    table.add_column("Description")
    
    # Implementation will fetch sites and populate table
    pass


@sites_app.command()
def show_site(site_id: str):
    """Show detailed information about a specific site.
    
    Args:
        site_id: The ID of the site to show.
    """
    pass
