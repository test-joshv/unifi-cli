"""Device command tests."""

from __future__ import annotations

from unifi.cli import app


def test_list_devices_table(runner, httpx_mock, configured_env, base_api_url, sample_device_response):
    httpx_mock.add_response(
        method="GET",
        url=f"{base_api_url}/s/default/stat/device",
        json=sample_device_response,
    )

    result = runner.invoke(app, ["devices", "list"])

    assert result.exit_code == 0
    assert "Core Switch" in result.output
    assert "usw-lite-8-poe" in result.output


def test_get_device_by_mac(runner, httpx_mock, configured_env, base_api_url, sample_device_response):
    httpx_mock.add_response(
        method="GET",
        url=f"{base_api_url}/s/default/stat/device",
        json=sample_device_response,
    )

    result = runner.invoke(app, ["devices", "get", "00:11:22:33:44:55"])

    assert result.exit_code == 0
    assert "Device Details" in result.output
    assert "Core Switch" in result.output


def test_devices_list_auth_error(runner, httpx_mock, configured_env, base_api_url):
    httpx_mock.add_response(
        method="GET",
        url=f"{base_api_url}/s/default/stat/device",
        status_code=401,
        json={"meta": {"rc": "error", "msg": "api.err.LoginRequired"}},
    )

    result = runner.invoke(app, ["devices", "list"])

    assert result.exit_code == 1
    assert "Authentication failed" in result.output
