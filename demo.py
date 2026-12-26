"""Quant-Grade / Cub Nexus | Offline teaching edition, Python 3.11+."""
import argparse
import json
from pathlib import Path
from collections import defaultdict


def evaluate(records):
    by_round = defaultdict(list)
    for number, owner, body, receipt in records:
        by_round[number].append((owner, body, receipt))
    rows = []
    for number in sorted(by_round, reverse=True):
        group = by_round[number]
        owner, body, receipt = group[0]
        if len(group) > 1:
            note = "Competing submissions"
        elif owner != "review":
            note = "Different recipient"
        elif not receipt or not body:
            note = "Incomplete write"
        elif receipt != body:
            note = "Body changed"
        else:
            rows.append((f"Round {number}", "Matching confirmation", True))
            return f"Resume round {number}", rows
        rows.append((f"Round {number}", note, False))
    return "No safe handoff", rows or [("Inbox", "Empty", False)]


def cases():
    return json.loads(Path(__file__).with_name("cases.json").read_text(encoding="utf-8"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, help="a JSON object with the named inputs for one case")
    args = parser.parse_args()
    runs = cases() if not args.input else [
        {"title": "Custom", "input": json.loads(args.input.read_text(encoding="utf-8"))}
    ]
    for case in runs:
        answer, rows = evaluate(**case["input"])
        print(f"\n{case['title']} | {answer}")
        for key, value, ok in rows:
            print(f"  {key:24} {value}  [{'OK' if ok else 'CHECK'}]")


if __name__ == "__main__":
    main()
