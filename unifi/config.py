"""Configuration management for the UniFi CLI using keyring for secure storage."""

import os
from dataclasses import dataclass


@dataclass
class Config:
    """Configuration settings for the UniFi CLI.
    
    Attributes:
        host: The hostname or IP address of the UniFi controller.
        port: The port number for HTTPS communication (default 8443).
        username: Username for authentication.
        password: Password for authentication (stored securely via keyring).
        verify_ssl: Whether to verify SSL certificates (default True).
    """
    
    host: str
    port: int = 8443
    username: str | None = None
    password: str | None = None
    verify_ssl: bool = True
    
    @classmethod
    def load(cls) -> "Config":
        """Load configuration from environment variables and keyring.
        
        Returns:
            A Config instance with loaded values.
            
        Priority:
            1. Environment variables (UNIFI_HOST, UNIFI_PORT, etc.)
            2. Keyring for password storage
            3. Default values
        """
        host = os.getenv("UNIFI_HOST")
        port = int(os.getenv("UNIFI_PORT", "8443"))
        username = os.getenv("UNIFI_USERNAME")
        
        # Password would be loaded from keyring in implementation
        password = None
        
        verify_ssl = os.getenv("UNIFI_VERIFY_SSL", "true").lower() != "false"
        
        return cls(
            host=host,
            port=port,
            username=username,
            password=password,
            verify_ssl=verify_ssl,
        )
    
    def save_password(self, service_name: str = "unifi-cli") -> None:
        """Save the password to keyring.
        
        Args:
            service_name: The service name for keyring storage (default 'unifi-cli').
        """
        pass
        
    @classmethod
    def load_password(cls, username: str, service_name: str = "unifi-cli") -> str | None:
        """Load the password from keyring.
        
        Args:
            username: The username to look up the password for.
            service_name: The service name for keyring storage (default 'unifi-cli').
            
        Returns:
            The stored password, or None if not found.
        """
        pass
