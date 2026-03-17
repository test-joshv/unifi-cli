"""UniFi API client for communicating with UniFi Network controllers."""


class UniFiClient:
    """Client for interacting with the UniFi Network API.
    
    Attributes:
        host: The hostname or IP address of the UniFi controller.
        port: The port number for HTTPS communication (default 8443).
        username: Username for authentication.
        password: Password for authentication.
        
    Raises:
        ConnectionError: If unable to connect to the controller.
        AuthenticationError: If credentials are invalid.
    """
    
    def __init__(self, host: str, port: int = 8443):
        """Initialize the UniFi client.
        
        Args:
            host: The hostname or IP address of the UniFi controller.
            port: The port number for HTTPS communication (default 8443).
        """
        self.host = host
        self.port = port
        
    def login(self, username: str, password: str) -> None:
        """Authenticate with the UniFi controller.
        
        Args:
            username: Username for authentication.
            password: Password for authentication.
            
        Raises:
            AuthenticationError: If credentials are invalid.
        """
        pass
        
    def get_sites(self):
        """Retrieve all sites from the UniFi controller."""
        pass
        
    def get_devices(self, site_id: str = "default"):
        """Retrieve all devices for a specific site.
        
        Args:
            site_id: The ID of the site to query (defaults to 'default').
            
        Returns:
            List of device objects.
        """
        pass
        
    def get_clients(self, site_id: str = "default"):
        """Retrieve all clients for a specific site.
        
        Args:
            site_id: The ID of the site to query (defaults to 'default').
            
        Returns:
            List of client objects.
        """
        pass
