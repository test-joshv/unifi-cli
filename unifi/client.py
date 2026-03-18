"""UniFi Network API client."""

from __future__ import annotations

from typing import Any

import httpx

from unifi.models.client_model import Client
from unifi.models.device import Device
from unifi.models.site import Site


class UniFiError(Exception):
    """Base exception for UniFi client errors."""


class UniFiAuthError(UniFiError):
    """Raised when authentication fails."""


class UniFiConnectionError(UniFiError):
    """Raised when connection or API request fails."""


class UniFiNotFoundError(UniFiError):
    """Raised when a requested object cannot be found."""


class UniFiClient:
    """HTTP client for UniFi OS Network API."""

    def __init__(
        self,
        host: str,
        api_key: str,
        verify_ssl: bool = False,
        timeout: float = 30.0,
    ) -> None:
        clean_host = host.replace("https://", "").replace("http://", "").strip("/")
        self.base_url = f"https://{clean_host}/proxy/network/api"
        self._client = httpx.Client(
            base_url=self.base_url,
            headers={
                "X-API-KEY": api_key,
                "Accept": "application/json",
                "Content-Type": "application/json",
            },
            verify=verify_ssl,
            timeout=timeout,
        )

    def close(self) -> None:
        self._client.close()

    def __enter__(self) -> "UniFiClient":
        return self

    def __exit__(self, exc_type, exc, tb) -> None:
        self.close()

    def _request(self, method: str, path: str, **kwargs: Any) -> Any:
        try:
            response = self._client.request(method, path, **kwargs)
        except httpx.RequestError as exc:
            raise UniFiConnectionError(f"Unable to connect to UniFi controller: {exc}") from exc

        if response.status_code in (401, 403):
            raise UniFiAuthError("Authentication failed. Check your API key.")
        if response.status_code == 404:
            raise UniFiNotFoundError("Requested resource not found.")
        if response.is_error:
            raise UniFiConnectionError(
                f"UniFi API request failed with HTTP {response.status_code}."
            )

        try:
            payload = response.json()
        except ValueError as exc:
            raise UniFiConnectionError("UniFi API returned invalid JSON.") from exc

        if isinstance(payload, dict):
            meta = payload.get("meta")
            if isinstance(meta, dict) and meta.get("rc") not in (None, "ok"):
                message = str(meta.get("msg") or meta.get("error") or "UniFi API error")
                if "login" in message.lower() or "api" in message.lower():
                    raise UniFiAuthError(message)
                raise UniFiConnectionError(message)
            if "data" in payload:
                return payload["data"]

        return payload

    def get_sites(self) -> list[Site]:
        data = self._request("GET", "/self/sites")
        if not isinstance(data, list):
            raise UniFiConnectionError("Unexpected response format for sites.")

        return [
            Site.model_validate(
                {
                    "id": site.get("_id") or site.get("id"),
                    "name": site.get("name", ""),
                    "desc": site.get("desc"),
                }
            )
            for site in data
        ]

    def get_devices(self, site: str) -> list[Device]:
        data = self._request("GET", f"/s/{site}/stat/device")
        if not isinstance(data, list):
            raise UniFiConnectionError("Unexpected response format for devices.")
        return [Device.model_validate(device) for device in data]

    def get_device(self, name_or_mac: str, site: str) -> Device:
        query = name_or_mac.strip().lower()
        for device in self.get_devices(site=site):
            if device.mac.lower() == query:
                return device
            if device.name and device.name.lower() == query:
                return device
            if device.id.lower() == query:
                return device
        raise UniFiNotFoundError(f"Device '{name_or_mac}' not found in site '{site}'.")

    def restart_device(self, mac: str, site: str) -> bool:
        payload = {"cmd": "restart", "mac": mac}
        _ = self._request("POST", f"/s/{site}/cmd/devmgr", json=payload)
        return True

    def get_clients(self, site: str, ssid: str | None = None) -> list[Client]:
        data = self._request("GET", f"/s/{site}/stat/sta")
        if not isinstance(data, list):
            raise UniFiConnectionError("Unexpected response format for clients.")

        clients = [Client.model_validate(client) for client in data]
        if ssid is None:
            return clients

        needle = ssid.lower()
        return [client for client in clients if (client.ssid or "").lower() == needle]

    def find_client(self, query: str, site: str) -> Client:
        needle = query.strip().lower()
        for client in self.get_clients(site=site):
            if client.mac.lower() == needle:
                return client
            if client.ip and client.ip.lower() == needle:
                return client
            if client.hostname and needle in client.hostname.lower():
                return client
        raise UniFiNotFoundError(f"Client '{query}' not found in site '{site}'.")
