"""Measure observed restore time and recoverable data loss from an exercise."""
import argparse
from datetime import datetime
import json
from pathlib import Path


def timestamp(value):
    parsed = datetime.fromisoformat(value)
    if parsed.utcoffset() is None:
        raise ValueError("timestamps must include a UTC offset")
    return parsed


def evaluate(exercise):
    interruption = timestamp(exercise["interruption"])
    restored = timestamp(exercise["validated_restore"])
    recovery_point = timestamp(exercise["recovered_data_as_of"])
    if not recovery_point <= interruption <= restored:
        raise ValueError("expected recovery point <= interruption <= validated restore")
    results = {}
    for name, observed in (
        ("rto", (restored - interruption).total_seconds() / 60),
        ("rpo", (interruption - recovery_point).total_seconds() / 60),
    ):
        target = exercise[f"{name}_minutes"]
        if type(target) is not int or target < 0:
            raise ValueError(f"{name.upper()} must be a non-negative whole number")
        results[name] = {"observed_minutes": observed, "target_minutes": target,
                         "met": observed <= target}
    validation = exercise["business_validation_passed"]
    if type(validation) is not bool:
        raise ValueError("business_validation_passed must be a boolean")
    results["business_validation_passed"] = validation
    results["passed"] = validation and results["rto"]["met"] and results["rpo"]["met"]
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("exercise", type=Path)
    args = parser.parse_args()
    try:
        report = evaluate(json.loads(args.exercise.read_text()))
    except (OSError, ValueError, TypeError, KeyError) as error:
        parser.error(str(error))
    print(json.dumps(report, indent=2))
    return 0 if report["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
