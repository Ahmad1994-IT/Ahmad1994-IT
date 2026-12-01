"""Compare recorded post-change observations against an approved baseline."""
import argparse
import json
from pathlib import Path


def validate(baseline, observations):
    failed = []
    missing = []
    for scenario, expected in sorted(baseline.items()):
        if scenario not in observations:
            missing.append(scenario)
        elif observations[scenario] != expected:
            failed.append({"check": scenario, "expected": expected,
                           "observed": observations[scenario]})
    return {"decision": "ROLLBACK" if failed else "HOLD" if missing else "ACCEPT",
            "failures": failed, "missing": missing}


def read_checks(path):
    data = json.loads(path.read_text())
    if not isinstance(data, dict) or any(
        type(value) is not bool for value in data.values()
    ):
        raise ValueError("expected an object mapping check names to booleans")
    return data


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("baseline", type=Path)
    parser.add_argument("observations", type=Path)
    args = parser.parse_args()
    try:
        baseline = read_checks(args.baseline)
        if not baseline:
            raise ValueError("baseline must contain at least one check")
        report = validate(baseline, read_checks(args.observations))
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(json.dumps(report, indent=2))
    return {"ACCEPT": 0, "ROLLBACK": 1, "HOLD": 2}[report["decision"]]


if __name__ == "__main__":
    raise SystemExit(main())
