"""Pytest fixtures and mock httpx transport setup for UniFi CLI tests."""

import pytest
from httpx import ASGITransport, AsyncClient, Response
from unittest.mock import MagicMock


@pytest.fixture
def mock_httpx_transport():
    """Create a mock httpx transport for testing.
    
    This fixture provides a way to mock HTTP responses without making
    actual network calls. Use with pytest-httpx or custom response mocking.
    
    Returns:
        A mock transport object that can be configured with expected responses.
    """
    return MagicMock()


@pytest.fixture
def sample_site_response():
    """Sample UniFi site API response for testing."""
    return {
        "meta": {"rc": "ok"},
        "data": [
            {
                "_id": "default",
                "name": "default",
                "desc": "Default Site"
            }
        ]
    }


@pytest.fixture
def sample_device_response():
    """Sample UniFi device API response for testing."""
    return {
        "meta": {"rc": "ok"},
        "data": [
            {
                "_id": "device123",
                "name": "test-device",
                "mac": "00:11:22:33:44:55",
                "type": "usw",
                "version": "7.0.104"
            }
        ]
    }


@pytest.fixture
def sample_client_response():
    """Sample UniFi client API response for testing."""
    return {
        "meta": {"rc": "ok"},
        "data": [
            {
                "_id": "client123",
                "name": "test-client",
                "mac": "AA:BB:CC:DD:EE:FF",
                "ip": "192.168.1.100"
            }
        ]
    }
