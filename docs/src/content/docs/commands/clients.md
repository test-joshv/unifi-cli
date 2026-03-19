---
title: "Clients Commands"
description: "Manage connected clients - list, filter by SSID, and find by IP/MAC/hostname"
---

# Clients Commands

Use the `clients` subcommand to view and manage devices connected to your UniFi network.

## List All Clients

Display all active clients currently connected to your network:

```bash
unifi clients list
```

This shows a table of all connected devices with their IP addresses, MAC addresses, hostnames, and which SSID they're connected to.

## Filter by SSID

Filter the client list to show only devices connected to a specific wireless network:

```bash
unifi clients list --ssid "MyWiFi"
```

### Example

```bash
# Show only guests on your guest network
unifi clients list --ssid "Guest-WiFi"

# Show only devices on your main network
unifi clients list --ssid "Home-Network-5G"
```

## Find a Specific Client

Search for a specific client by IP address, MAC address, or hostname:

```bash
unifi clients find <ip|mac|hostname>
```

### Examples

```bash
# Find by IP address
unifi clients find 192.168.1.45

# Find by MAC address
unifi clients find aa:bb:cc:dd:ee:ff

# Find by hostname
unifi clients find "josh-laptop"
```

This is useful for quickly locating a specific device without scanning through the full client list.

## Command Summary

| Command | Description |
|---------|-------------|
| `clients list` | List all active clients |
| `clients list --ssid "NetworkName"` | Filter clients by SSID |
| `clients find <ip\|mac\|hostname>` | Find a specific client |

## Use Cases

- **Inventory**: Get a quick count of connected devices with `clients list`
- **Troubleshooting**: Find which AP a device is connected to using `find`
- **Guest Network Monitoring**: Check who's on your guest network with `--ssid`
- **IP Address Lookup**: Find the MAC address for an IP you see in logs

## Related Commands

- [Devices](./devices.md) — Manage access points and switches
- [Sites](./sites.md) — List all sites
- [Networks](./networks.md) — List configured networks
