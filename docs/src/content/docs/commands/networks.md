---
title: "Networks Commands"
description: "List configured networks on your UniFi controller"
---

# Networks Commands

Use the `networks` subcommand to view all configured networks (Wi-Fi SSIDs and wired networks) on your UniFi Network controller.

## List All Networks

Display all configured networks for the current site:

```bash
unifi networks list
```

This shows a table of all networks including Wi-Fi SSIDs, VLAN IDs, and network types.

### Example Output

```
┏━━━━━━━━━━━━━━━━━━┳━━━━━━━━━┳━━━━━━━━━━━━┳━━━━━━━━━━┓
┃ Network Name     ┃ Type    ┃ VLAN ID    ┃ SSID     ┃
┡━━━━━━━━━━━━━━━━━━╇━━━━━━━━━╇━━━━━━━━━━━━╇━━━━━━━━━━┩
│ Guest-WiFi       │ wireless┃ 100        │ Guest-5G │
│ Home-Network     │ wireless┃ 10         │ Home-5G  │
│ IoT              │ wireless┃ 200        │ IoT      │
│ Management       │ wired   ┃ 99         │          │
└──────────────────┴─────────┴────────────┴──────────┘
```

## Use Cases

- **Network inventory**: See all configured networks at a glance
- **VLAN planning**: Review VLAN ID assignments across your network
- **SSID verification**: Confirm which SSIDs are active and their settings
- **Troubleshooting**: Verify network configurations when clients can't connect

## Command Summary

| Command | Description |
|---------|-------------|
| `networks list` | List all configured networks for the current site |

## Related Commands

- [Devices](./devices.md) — Manage access points and switches
- [Clients](./clients.md) — Manage connected clients (filter by SSID)
- [Sites](./sites.md) — List all sites
- [Config](./config.md) — Configure the CLI
