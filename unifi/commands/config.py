"""Configuration management commands for the UniFi CLI."""

import typer


config_app = typer.Typer()


@config_app.command()
def show():
    """Show current configuration (without sensitive data)."""
    pass


@config_app.command()
def set_host(host: str):
    """Set the UniFi controller host.
    
    Args:
        host: The hostname or IP address of the UniFi controller.
    """
    pass


@config_app.command()
def set_port(port: int):
    """Set the UniFi controller port.
    
    Args:
        port: The port number for HTTPS communication (default 8443).
    """
    pass


@config_app.command()
def set_username(username: str):
    """Set the UniFi username.
    
    Args:
        username: The username for authentication.
    """
    pass


@config_app.command()
def set_password():
    """Set the UniFi password (stored securely via keyring)."""
    pass
