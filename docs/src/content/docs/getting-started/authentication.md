---
title: "Authentication"
description: "Configure your UniFi API key for unifi-cli"
---

# Authentication

`unifi-cli` uses API key authentication via the `X-API-KEY` header. Your API key is stored securely in your system's keyring — never written to disk as a plain text file.

## Getting Your API Key

1. Log into your UniFi controller web interface
2. Navigate to **Network → Settings → System → API**
3. Generate a new API key
4. Copy the generated key (you won't be able to see it again)

## Configuring unifi-cli

Once you have your API key, configure the CLI:

```bash
# Set your controller's hostname or IP address
unifi config set-host 192.168.1.1

# Optionally set a custom port (default is 443)
unifi config set-port 443

# Store your API key securely
unifi config set-key
```

When you run `set-key`, the CLI will prompt you to enter the API key. It will be stored in your system's secure credential store.

## Viewing Current Configuration

To see your current configuration (the API key is masked for security):

```bash
unifi config show
```

Example output:

```
Host: 192.168.1.1
Port: 443
API Key: ••••••••••••••••••••••••••••••••••••••••••••••••••••••••••••••
```

## Security Notes

- Your API key is stored in your system's secure credential store (keyring on Linux, Keychain on macOS, Credential Manager on Windows)
- The key is never written to disk as plain text
- Never share your API key or commit it to version control
- You can regenerate API keys from the UniFi controller if needed

## Next Steps

Now that you're authenticated, explore the [Commands Reference](../commands/devices.md) to start managing your network.
