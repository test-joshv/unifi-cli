---
title: "Installation"
description: "Install unifi-cli and learn about system requirements"
---

# Installation

## Requirements

Before installing `unifi-cli`, ensure you have the following:

- **Python 3.10+** — The CLI is built with Python
- **UniFi OS controller** — UDM, UDM Pro, UDM SE, or a hosted UniFi Network controller
- **API key** — You'll need an API key from your UniFi controller (see [Authentication](./authentication.md))

## Install via pip

The standard installation method:

```bash
pip install unifi-cli
```

## Install via uv

For faster, more reliable installs using [`uv`](https://astral.sh/uv):

```bash
uv tool install unifi-cli
```

## Verify Installation

After installation, verify the CLI is available:

```bash
unifi --help
```

You should see the help output listing all available commands.

## Next Steps

1. [Authenticate](./authentication.md) — Get your API key and configure the CLI
2. [Commands Reference](../commands/devices.md) — Start managing your UniFi network
