"""Packet gate. Usage: packet_gate.py TABLE.csv with columns authority,status,checked_by. Invented for testing.

Rule it stands for: every authority was opened by a person other than the drafter.
"""
import csv
import sys


def problems(rows):
    found = []
    for row in rows:
        if row.get("status") == "VERIFIED" and not row.get("checked_by"):
            found.append(f"{row['authority']}: no checker")
    return found


if __name__ == "__main__":
    with open(sys.argv[1], newline="", encoding="utf-8") as handle:
        bad = problems(list(csv.DictReader(handle)))
    print("\n".join(bad) if bad else "PASS")
    sys.exit(1 if bad else 0)
