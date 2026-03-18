"""Authentication configuration tests."""

from __future__ import annotations

from unittest.mock import Mock

from unifi.config import get_api_key


def test_unifi_api_key_env_var_overrides_keyring(monkeypatch):
    monkeypatch.setenv("UNIFI_API_KEY", "env-api-key")
    mock_get_password = Mock(return_value="keyring-api-key")
    monkeypatch.setattr("unifi.config.keyring.get_password", mock_get_password)

    assert get_api_key() == "env-api-key"
    mock_get_password.assert_not_called()
