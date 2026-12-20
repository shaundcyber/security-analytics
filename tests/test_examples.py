import csv
import sys
import unittest
from datetime import date
from pathlib import Path
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
for folder in ("canvas-demand", "windows-triage", "patch-review"):
    sys.path.insert(0, str(ROOT / folder))

from compare import compare, read
from demand import baseline
from triage import alerts


def sample(name):
    with (ROOT / name).open(newline="") as stream:
        return list(csv.DictReader(stream))


class Examples(unittest.TestCase):
    def setUp(self):
        self.events = sample("windows-triage/events.csv")

    def test_success_resets_history(self):
        self.assertEqual(list(alerts(reversed(self.events))),
                         [("2026-04-09T08:03:00Z", "WS-02", "alex", "192.0.2.8", 3)])

    def test_window(self):
        self.assertFalse(list(alerts(self.events, minutes=2)))
        self.assertEqual(len(list(alerts(self.events, minutes=3))), 1)

    def test_separate_sources(self):
        self.events[0]["source"] = "192.0.2.99"
        self.assertFalse(list(alerts(self.events)))

    def test_incomplete_scan(self):
        states = {row[2]: row[0] for row in compare(read("findings.csv"), {"web-01"})}
        self.assertEqual(states, {"LAB-001": "no longer detected", "LAB-002": "persistent",
                                  "LAB-003": "rescan needed", "LAB-004": "new"})

    def test_weekday_and_batches(self):
        rows = sample("canvas-demand/logins.csv")
        self.assertEqual(baseline(rows, date(2026, 5, 7)), (1212, 1010, 20))

    def test_missing_target(self):
        with self.assertRaises(ValueError):
            baseline([], date(2026, 5, 7))

    def test_dashboard_source(self):
        folder = ROOT / "security-monitoring"
        queries = ElementTree.parse(folder / "dashboard.xml").findall(".//query")
        self.assertEqual(len(queries), 2)
        self.assertEqual(queries[0].text.strip(), (folder / "failures.spl").read_text().strip())
