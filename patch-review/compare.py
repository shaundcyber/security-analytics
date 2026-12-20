"""Reconcile two scan exports with an independent coverage record."""
import csv
from pathlib import Path


def compare(rows, covered):
    before, after = {}, {}
    for row in rows:
        key = row["asset"], row["check"], row["port"]
        group = {"before": before, "after": after}[row["scan"]]
        group[key] = max(float(row["cvss"]), group.get(key, 0))
    for key in sorted(before.keys() | after.keys()):
        if key in after:
            status = "persistent" if key in before else "new"
        elif key[0] in covered:
            status = "no longer detected"
        else:
            status = "rescan needed"
        yield status, *key, after.get(key, before.get(key))


def read(name):
    with Path(__file__).with_name(name).open(newline="") as stream:
        return list(csv.DictReader(stream))


if __name__ == "__main__":
    covered = {r["asset"] for r in read("coverage.csv") if r["complete"] == "yes"}
    for result in sorted(compare(read("findings.csv"), covered), key=lambda r: -r[-1]):
        print(*result, sep=" | ")
