# unifi-cli — Agent Instructions

A modern Python CLI for UniFi networking. Built on Typer + the official UniFi API. Goal: the CLI tool that network engineers actually want to use when managing UniFi from the terminal.

**Repo:** https://github.com/test-joshv/unifi-cli
**PyPI target:** `pip install unifi-cli` → `unifi` command

## Stack

- **Typer** — CLI framework (built on Click, type hints, auto --help)
- **httpx** — HTTP client
- **rich** — terminal output (tables, colors, spinners)
- **pydantic v2** — response models and validation
- **keyring** — secure credential storage
- **pytest + pytest-httpx** — all tests mock HTTP, no real controller needed
- **uv** — package management

## Project Structure

```
unifi/
  __init__.py
  cli.py              # Main Typer app
  client.py           # UniFi API client
  config.py           # Config file + keyring auth
  models/
    device.py
    client_model.py   # avoid shadowing 'client'
    network.py
    site.py
  commands/
    devices.py
    clients.py
    networks.py
    sites.py
    config.py

tests/
  conftest.py         # Fixtures, mock httpx transport
  test_devices.py
  test_clients.py
  test_networks.py
  test_auth.py
  test_output.py

pyproject.toml
README.md
.github/workflows/ci.yml
```

## Auth

- API key stored in system keyring (`keyring` lib)
- Config at `~/.config/unifi-cli/config.toml` for host/default site
- Env vars override: `UNIFI_API_KEY`, `UNIFI_HOST`, `UNIFI_SITE`
- Official API: `https://{host}/proxy/network/api` with `X-API-KEY` header

## MVP Commands (Phase 1)

```bash
unifi config set-key        # Store API key in keyring
unifi config set-host       # Store controller URL
unifi config show           # Show config (masked key)

unifi sites list

unifi devices list [--site SITE] [--output table|json|yaml]
unifi devices get <name-or-mac>
unifi devices restart <name-or-mac>

unifi clients list [--site SITE] [--ssid SSID]
unifi clients find <ip|mac|hostname>
```

## Output

- Default: `rich` table
- `--output json` → raw JSON
- `--output yaml` → YAML
- `--output table` → rich table (default)

## Testing Rules

- **No real controller** — use `pytest-httpx` to mock all HTTP calls
- Every command must have at least one happy-path test and one error test
- Run `pytest` — all tests must pass before any commit
- Coverage target: 90%+ on `unifi/client.py` and `unifi/models/`

## pyproject.toml entry point

```toml
[project.scripts]
unifi = "unifi.cli:app"
```

## Agent Rules

- Work in `/home/joshv/.openclaw/workspace/projects/unifi-cli`
- Feature branches: `feature/phase-1-mvp`, `feature/devices-command`, etc.
- Never push to main directly
- Run `pytest` before every commit - must be green
- Commit messages: `feat:`, `fix:`, `test:`, `docs:`
- Do NOT hardcode any API keys or real controller URLs in tests

## Phase Plan

- **Phase 1 (NOW):** pyproject.toml + structure, config commands, client.py, sites list, devices list/get/restart, clients list/find, full tests, CI, README
- **Phase 2:** block/unblock, provision, VLAN/network management, Homebrew tap
- **Phase 3:** ClawMart skill (`unifi-network`), `unifi monitor` live dashboard
