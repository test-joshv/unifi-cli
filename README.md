# UniFi CLI

A terminal-first CLI for managing UniFi Network controllers.

## Installation

```bash
pip install unifi-cli
```

## Quick Start

```bash
unifi config set-key
unifi config set-host unifi.local
unifi devices list
```

## Example Output

```text
               Devices in default
+----------------+------------------+-------------------+-------------+-------+---------+
| Name           | Type             | MAC               | IP          | State | Version |
+----------------+------------------+-------------------+-------------+-------+---------+
| Core Switch    | usw-lite-8-poe   | 00:11:22:33:44:55 | 192.168.1.2 | 1     | 7.0.104 |
| Office AP      | u6-pro           | 66:77:88:99:AA:BB | 192.168.1.3 | 1     | 7.0.104 |
+----------------+------------------+-------------------+-------------+-------+---------+
```
