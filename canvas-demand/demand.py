"""Compare a target day with earlier matching weekdays."""
import csv
from collections import Counter
from datetime import date
from pathlib import Path
from statistics import median


def baseline(rows, target):
    daily = Counter()
    for row in rows:
        day = date.fromisoformat(row["date"])
        count = int(row["logins"])
        if count < 0:
            raise ValueError("Login counts must be nonnegative")
        daily[day] += count
    prior = [n for day, n in daily.items()
             if day < target and day.weekday() == target.weekday()]
    if target not in daily or not prior or median(prior) == 0:
        raise ValueError("Need a target and a nonzero comparison median")
    typical = median(prior)
    return daily[target], typical, 100 * (daily[target] - typical) / typical


if __name__ == "__main__":
    with Path(__file__).with_name("logins.csv").open(newline="") as stream:
        total, typical, delta = baseline(csv.DictReader(stream), date(2026, 5, 7))
        print(f"Reading Day: {total} | prior Thursday median: {typical:g} | change: {delta:+.1f}%")
