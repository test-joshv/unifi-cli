---
title: "Devices Commands"
description: "Manage UniFi devices - list, inspect, and restart access points, switches, and gateways"
---

# Devices Commands

Use the `devices` subcommand to manage all connected UniFi devices including access points, switches, and gateways.

## List All Devices

Display all devices in a formatted table (default output):

```bash
unifi devices list
```

### Output Formats

The CLI supports multiple output formats for scripting and automation:

```bash
# Table format (default)
unifi devices list

# JSON output - ideal for piping to jq or other tools
unifi devices list --output json

# YAML output
unifi devices list --output yaml
```

### Example Output

```
                  Devices — default
┏━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━┳━━━━━━━┳━━━━━━━━━┓
┃ Name           ┃ Type             ┃ MAC               ┃ IP          ┃ State ┃ Version ┃
┡━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━╇━━━━━━━╇━━━━━━━━━┩
│ Core Switch    │ usw-lite-8-poe   │ 00:11:22:33:44:55 │ 10.0.0.2    │ 1     │ 7.0.104 │
│ Office AP      │ u6-pro           │ 66:77:88:99:AA:BB │ 10.0.0.3    │ 1     │ 7.0.104 │
└────────────────┴──────────────────┴───────────────────┴─────────────┴───────┴─────────┘
```

## Get Device Details

Retrieve detailed information for a specific device by name or MAC address:

```bash
unifi devices get <name-or-mac>
```

### Examples

```bash
# By device name
unifi devices get "Office AP"

# By MAC address
unifi devices get 66:77:88:99:AA:BB
```

## Restart a Device

Restart (reboot) a specific device by name or MAC address:

```bash
unifi devices restart <name-or-mac>
```

### Examples

```bash
# Restart by name
unifi devices restart "Office AP"

# Restart by MAC address
unifi devices restart 66:77:88:99:AA:BB
```

## Command Summary

| Command | Description |
|---------|-------------|
| `devices list` | List all connected devices |
| `devices list --output json` | List devices as JSON |
| `devices list --output yaml` | List devices as YAML |
| `devices get <name-or-mac>` | Get details for one device |
| `devices restart <name-or-mac>` | Restart a device |

## Related Commands

- [Clients](./clients.md) — Manage connected clients
- [Sites](./sites.md) — List all sites
- [Networks](./networks.md) — List configured networks
