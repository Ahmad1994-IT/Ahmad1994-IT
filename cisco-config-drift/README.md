# Network Configuration Drift Checker — Cisco-style Offline Lab

**Learning links:** CCNA, CCNP Enterprise, Cisco Network Automation, Python scripting.

## Scenario
A network lead wants a repeatable pre-change review for management-plane configuration and switching controls. The code parses **small synthetic, IOS-like config extracts** and compares them to an illustrative baseline.

## What it checks
- Explicit SSH version 2 and SSH-only VTY transport
- Unencrypted HTTP management enabled
- Trunk allowed-VLAN restrictions
- BPDU Guard on example access interfaces

## Run
```bash
python cisco-config-drift/scan.py cisco-config-drift/sample_switch.txt
python cisco-config-drift/scan.py cisco-config-drift/demo_insecure_switch.txt
python -m unittest discover -s cisco-config-drift/tests -v
```

## Operational approach
In a real implementation: collect permissioned backups, redact secrets, validate platform and command support, compare to a formally approved baseline, peer-review exceptions, raise change records and test rollback before modifying devices.

**Limits:** This is intentionally a limited educational parser, not a complete IOS/IOS-XE configuration parser. Some enterprises enable different guardrails on access ports or use AAA/SSH settings beyond these examples. No networking device is accessed or configured.
