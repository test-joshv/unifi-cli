---
title: "Config Commands"
description: "Configure unifi-cli - set host, port, and API key"
---

# Config Commands

Use the `config` subcommand to manage your CLI settings including controller hostname, port, and API key.

## Set Controller Host

Specify the hostname or IP address of your UniFi Network controller:

```bash
unifi config set-host <host>
```

### Examples

```bash
# By IP address
unifi config set-host 192.168.1.1

# By hostname
unifi config set-host unifi.local

# By public DNS (for remote controllers)
unifi config set-host myunifi.example.com
```

## Set Controller Port

Specify the port your UniFi controller is listening on. The default is `443` for HTTPS:

```bash
unifi config set-port <port>
```

### Examples

```bash
# Default secure port (most common)
unifi config set-port 443

# Alternative port if configured
unifi config set-port 8443
```

## Set API Key

Store your UniFi API key securely in your system's credential store:

```bash
unifi config set-key
```

When you run this command, the CLI will prompt you to enter your API key. The key is stored encrypted in your system's secure credential store (keyring on Linux, Keychain on macOS, Credential Manager on Windows) — never written to disk as plain text.

### Getting Your API Key

1. Log into your UniFi controller web interface
2. Navigate to **Network → Settings → System → API**
3. Generate a new API key
4. Copy the key and run `unifi config set-key` to paste it in

## Show Current Configuration

View your current configuration settings:

```bash
unifi config show
```

The API key is masked for security:

```
Host: 192.168.1.1
Port: 443
API Key: ••••••••••••••••••••••••••••••••••••••••••••••••••••••••••••••
```

## Command Summary

| Command | Description |
|---------|-------------|
| `config set-host <host>` | Set controller hostname or IP |
| `config set-port <port>` | Set port (default: 443) |
| `config set-key` | Store API key in keyring (prompts for input) |
| `config show` | Show current config (key is masked) |

## Security Notes

- Your API key is stored securely in your system's credential store
- The key is never written to disk as plain text
- Never share your API key or commit it to version control
- You can regenerate keys from the UniFi controller if needed

## Related Commands

- [Devices](./devices.md) — Manage access points and switches
- [Clients](./clients.md) — Manage connected clients
- [Sites](./sites.md) — List all sites
