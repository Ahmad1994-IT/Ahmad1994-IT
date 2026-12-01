"""Triage operator observations from a BigBlueButton smoke test."""
import argparse
import json
from pathlib import Path
import sys

CHECKS = (
    ("tls", "Check the certificate, public hostname and HTTPS routing."),
    ("api_create", "Check the API return code, endpoint and server-side signing configuration."),
    ("html5_join", "Check the join redirect, HTML5 asset requests and reverse proxy routing."),
    ("websocket", "Check the WebSocket upgrade and the proxy route to the signalling service."),
    ("media", "Check audio from a representative client network and review ICE/TURN results."),
)


def assess(observations):
    statuses = {}
    for key, _ in CHECKS:
        value = observations.get(key)
        if value not in ("pass", "fail", "unknown", None):
            raise ValueError(f"{key}: expected pass, fail or unknown")
        statuses[key] = value or "unknown"
    failed = [key for key, status in statuses.items() if status == "fail"]
    unknown = [key for key, status in statuses.items() if status == "unknown"]
    pending = failed or unknown
    advice = dict(CHECKS)
    return {
        "status": "failed" if failed else "incomplete" if unknown else "ready",
        "failed_checks": failed,
        "unverified_checks": unknown,
        "next_check": advice[pending[0]] if pending else None,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("observations", type=Path)
    args = parser.parse_args()
    try:
        observations = json.loads(args.observations.read_text())
        if not isinstance(observations, dict):
            raise ValueError("expected a JSON object")
        report = assess(observations)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(json.dumps(report, indent=2))
    return {"ready": 0, "failed": 1, "incomplete": 2}[report["status"]]


if __name__ == "__main__":
    sys.exit(main())
