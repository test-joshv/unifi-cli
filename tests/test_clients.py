"""Client command tests."""

from __future__ import annotations

from unifi.cli import app


def test_list_clients(runner, httpx_mock, configured_env, base_api_url, sample_client_response):
    httpx_mock.add_response(
        method="GET",
        url=f"{base_api_url}/s/default/stat/sta",
        json=sample_client_response,
    )

    result = runner.invoke(app, ["clients", "list"])

    assert result.exit_code == 0
    assert "macbook-pro" in result.output
    assert "OfficeWiFi" in result.output


def test_find_client_by_ip(runner, httpx_mock, configured_env, base_api_url, sample_client_response):
    httpx_mock.add_response(
        method="GET",
        url=f"{base_api_url}/s/default/stat/sta",
        json=sample_client_response,
    )

    result = runner.invoke(app, ["clients", "find", "192.168.1.100"])

    assert result.exit_code == 0
    assert "Client Match" in result.output
    assert "AA:BB:CC:DD:EE:FF" in result.output
