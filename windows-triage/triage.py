"""Review a normalized Windows Security log export in UTC."""
import csv
from collections import defaultdict, deque
from datetime import datetime, timedelta
from pathlib import Path


def alerts(rows, minutes=5, threshold=3):
    failures = defaultdict(deque)
    for row in sorted(rows, key=lambda r: r["timestamp"]):
        now = datetime.strptime(row["timestamp"], "%Y-%m-%dT%H:%M:%SZ")
        key = row["host"], row["user"], row["source"]
        queue = failures[key]
        while queue and now - queue[0] > timedelta(minutes=minutes):
            queue.popleft()
        if row["event_id"] == "4625":
            queue.append(now)
        elif row["event_id"] == "4624":
            if len(queue) >= threshold:
                yield row["timestamp"], *key, len(queue)
            queue.clear()


if __name__ == "__main__":
    with Path(__file__).with_name("events.csv").open(newline="") as log:
        for timestamp, host, user, source, count in alerts(csv.DictReader(log)):
            print(f"{timestamp} {host} {user} from {source}: success after {count} failures")
