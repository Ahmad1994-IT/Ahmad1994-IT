"""Summarise reachability from an offline branch-site exercise."""
import argparse
import csv
import json


def summarise(rows):
    checks = {}
    for service, route, state in rows:
        if not service or route not in {"primary", "backup"} or state not in {"up", "down"}:
            raise ValueError("expected service, primary/backup, up/down")
        paths = checks.setdefault(service, {})
        if route in paths:
            raise ValueError(f"duplicate observation for {service} on {route}")
        paths[route] = state
    return {
        service: {
            "primary": paths.get("primary", "unknown"),
            "backup": paths.get("backup", "unknown"),
            "decision": (
                "hold" if len(paths) < 2 else
                "primary available" if paths["primary"] == "up" else
                "backup verified" if paths["backup"] == "up" else
                "escalate"
            ),
        }
        for service, paths in sorted(checks.items())
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("observations", type=argparse.FileType("r"))
    args = parser.parse_args()
    try:
        with args.observations as source:
            reader = csv.reader(source)
            if next(reader, None) != ["service", "route", "state"]:
                raise ValueError("expected service,route,state header")
            report = summarise(reader)
        if not report:
            raise ValueError("at least one observation is required")
    except (ValueError, csv.Error) as error:
        parser.error(str(error))
    print(json.dumps(report, indent=2))
