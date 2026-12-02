"""Summarise busy-period Wi-Fi demand from an offline CSV."""

import argparse
import csv
import math


def report(path):
    with open(path, newline="", encoding="utf-8") as source:
        for line, row in enumerate(csv.DictReader(source), start=2):
            zone = row["zone"].strip()
            clients, limit = int(row["clients"]), int(row["client_limit"])
            mbps, budget = float(row["mbps"]), float(row["mbps_limit"])
            if not zone or clients < 0 or limit <= 0 or mbps < 0 or budget <= 0:
                raise ValueError(f"row {line}: invalid zone, demand or limit")
            if not math.isfinite(mbps) or not math.isfinite(budget):
                raise ValueError(f"row {line}: bandwidth must be finite")
            client_use, bandwidth_use = clients / limit, mbps / budget
            peak = max(client_use, bandwidth_use)
            status = "OVER" if peak > 1 else "WATCH" if peak >= 0.8 else "OK"
            yield f"{zone}: {status} ({client_use:.0%} clients, {bandwidth_use:.0%} bandwidth)"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file")
    args = parser.parse_args()
    try:
        results = list(report(args.csv_file))
    except (OSError, ValueError, KeyError, AttributeError) as error:
        parser.error(str(error))
    if not results:
        parser.error("CSV contains no zone measurements")
    print("\n".join(results))


if __name__ == "__main__":
    main()
