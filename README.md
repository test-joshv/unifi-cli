# unifi-cli

A terminal-first CLI for managing UniFi Network controllers. Built for network engineers who live in the terminal.

## Features

- **Devices** — list, inspect, and restart access points, switches, and gateways
- **Clients** — list active clients, filter by SSID, find by IP/MAC/hostname
- **Sites** — list all sites on your controller
- **Networks** — list configured networks per site
- **Flexible output** — table (default), JSON, or YAML for piping/scripting
- **Secure auth** — API key stored in system keyring (never in a file)
- **Modern UniFi OS API** — uses `X-API-KEY` header, not legacy session auth

## Requirements

- Python 3.10+
- UniFi OS controller (UDM, UDM Pro, UDM SE, or hosted controller)
- API key from your controller (Network → System → API)

## Installation

```bash
pip install unifi-cli
```

Or with `uv`:

```bash
uv tool install unifi-cli
```

## Quick Start

```bash
# Point at your controller
unifi config set-host 192.168.1.1

# Store your API key securely (prompts for input)
unifi config set-key

# List all devices
unifi devices list

# List connected clients
unifi clients list
```

## Getting Your API Key

1. Log into your UniFi controller
2. Go to **Network → Settings → System → API**
3. Generate a new API key
4. Run `unifi config set-key` and paste it in

## Commands

### Config

```bash
unifi config set-host <host>   # Set controller hostname or IP
unifi config set-port <port>   # Set port (default: 443)
unifi config set-key           # Store API key in keyring (prompts)
unifi config show              # Show current config (key is masked)
```

### Devices

```bash
unifi devices list                        # List all devices (table)
unifi devices list --output json          # JSON output
unifi devices list --output yaml          # YAML output
unifi devices get <name-or-mac>           # Get details for one device
unifi devices restart <name-or-mac>       # Restart a device
```

### Clients

```bash
unifi clients list                        # List all active clients
unifi clients list --ssid "MyWiFi"        # Filter by SSID
unifi clients find <ip|mac|hostname>      # Find a specific client
```

### Sites

```bash
unifi sites list                          # List all sites
```

### Networks

```bash
unifi networks list                       # List configured networks
```

## Example Output

```
                  Devices — default
┏━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━┳━━━━━━━┳━━━━━━━━━┓
┃ Name           ┃ Type             ┃ MAC               ┃ IP          ┃ State ┃ Version ┃
┡━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━╇━━━━━━━╇━━━━━━━━━┩
│ Core Switch    │ usw-lite-8-poe   │ 00:11:22:33:44:55 │ 10.0.0.2    │ 1     │ 7.0.104 │
│ Office AP      │ u6-pro           │ 66:77:88:99:AA:BB │ 10.0.0.3    │ 1     │ 7.0.104 │
└────────────────┴──────────────────┴───────────────────┴─────────────┴───────┴─────────┘
```

## Development

```bash
git clone https://github.com/test-joshv/unifi-cli
cd unifi-cli
uv sync
uv run pytest tests/
```

## License

MIT
