---
title: "Sites Commands"
description: "List all UniFi Network sites on your controller"
---

# Sites Commands

Use the `sites` subcommand to view all configured sites on your UniFi Network controller.

## List All Sites

Display all sites configured on your controller:

```bash
unifi sites list
```

This shows a table of all sites with their names and IDs. The "default" site is created automatically when you first set up your controller.

### Example Output

```
┏━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━┓
┃ Site Name     ┃ Site ID        ┃
┡━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━┩
│ default       │ 5f8a1b2c3d4e5f │
│ office        │ 6g9h0i1j2k3l4m │
│ warehouse     │ 7n8o9p0q1r2s3t │
└───────────────┴────────────────┘
```

## Use Cases

- **Multi-site management**: See all sites at a glance if you manage multiple locations
- **Site ID lookup**: Get the site ID for API calls or scripting
- **Inventory**: Verify which sites are configured on your controller

## Command Summary

| Command | Description |
|---------|-------------|
| `sites list` | List all configured sites |

## Related Commands

- [Devices](./devices.md) — Manage access points and switches
- [Clients](./clients.md) — Manage connected clients
- [Networks](./networks.md) — List configured networks per site
- [Config](./config.md) — Configure the CLI
