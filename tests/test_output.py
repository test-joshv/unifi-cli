"""Output format tests."""

from __future__ import annotations

import json

from unifi.cli import app


def test_devices_list_json_output_is_valid_json(
    runner, httpx_mock, configured_env, base_api_url, sample_device_response
):
    httpx_mock.add_response(
        method="GET",
        url=f"{base_api_url}/s/default/stat/device",
        json=sample_device_response,
    )

    result = runner.invoke(app, ["devices", "list", "--output", "json"])

    assert result.exit_code == 0
    payload = json.loads(result.output)
    assert isinstance(payload, list)
    assert payload[0]["mac"] == "00:11:22:33:44:55"
