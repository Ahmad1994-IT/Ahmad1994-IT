"""Static audit for deliberately simplified zone policies; no device connections."""
import ipaddress
import json
import sys
from pathlib import Path

SENSITIVE = {"admin", "app_servers"}
UNTRUSTED = {"guest", "student"}


def assess(policy):
    findings = []
    zones = policy.get("zones")
    rules = policy.get("rules")
    if not isinstance(zones, dict) or not isinstance(rules, list):
        raise ValueError("Input requires 'zones' object and 'rules' array")
    if policy.get("default_action") != "deny":
        findings.append("HIGH: Policy must default to deny")
    for zone, subnet in zones.items():
        try:
            ipaddress.ip_network(subnet, strict=True)
        except ValueError as exc:
            raise ValueError(f"Invalid subnet for {zone}: {exc}") from exc
    if len(set(zones.values())) != len(zones):
        findings.append("MEDIUM: Duplicate zone subnets")
    ids = set()
    for index, rule in enumerate(rules, 1):
        if not isinstance(rule, dict):
            raise ValueError(f"Rule {index} is not an object")
        rid = rule.get("id", f"item-{index}")
        if rid in ids:
            findings.append(f"MEDIUM: Duplicate rule ID {rid}")
        ids.add(rid)
        src, dst = rule.get("source"), rule.get("destination")
        action, proto, port = rule.get("action"), rule.get("protocol"), rule.get("port")
        if src not in zones and src != "any":
            raise ValueError(f"{rid}: unknown source zone {src!r}")
        if dst not in zones and dst != "any":
            raise ValueError(f"{rid}: unknown destination zone {dst!r}")
        if action not in {"allow", "deny"}:
            raise ValueError(f"{rid}: action must be allow or deny")
        if proto not in {"tcp", "udp", "icmp", "any"}:
            raise ValueError(f"{rid}: invalid protocol")
        if port != "any" and (not isinstance(port, int) or isinstance(port, bool) or not 1 <= port <= 65535):
            raise ValueError(f"{rid}: invalid port")
        if proto == "icmp" and port != "any":
            raise ValueError(f"{rid}: icmp rules must use port 'any'")
        if action == "allow":
            if src == "any" or dst == "any" or (proto == "any" and port == "any"):
                findings.append(f"HIGH: {rid} allows broad source, destination or all services")
            if src in UNTRUSTED and (dst in SENSITIVE or dst == "any"):
                findings.append(f"HIGH: {rid} exposes privileged zone to {src}")
            if port in {22, 3389, 445} and src != "admin":
                findings.append(f"MEDIUM: {rid} permits management port {port} outside admin zone")
            if not rule.get("reason"):
                findings.append(f"LOW: {rid} has no business justification")
    return findings


def main(argv=None):
    argv = argv if argv is not None else sys.argv[1:]
    if len(argv) != 1:
        print("Usage: python audit.py POLICY.json", file=sys.stderr)
        return 2
    try:
        policy = json.loads(Path(argv[0]).read_text(encoding="utf-8"))
        issues = assess(policy)
    except (ValueError, OSError, json.JSONDecodeError) as exc:
        print(f"Input error: {exc}", file=sys.stderr)
        return 2
    print(f"Network policy audit: {len(issues)} finding(s)")
    for issue in issues:
        print("-", issue)
    return 1 if issues else 0


if __name__ == "__main__":
    raise SystemExit(main())
