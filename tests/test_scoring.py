"""Check the worked reviews against the first-match severity rules in SKILL.md."""

from collections import Counter
from itertools import product
from pathlib import Path
import re
import unittest


ROOT = Path(__file__).resolve().parents[1]
LEVELS = ("low", "medium", "high")


def severity(load, likelihood, cost):
    if load == "high" and likelihood != "low" and cost != "low":
        return "Fatal"
    highs = (load, likelihood, cost).count("high")
    return ("Minor", "Moderate", "Serious", "Serious")[highs]


def check_row(cell):
    match = re.fullmatch(r"(\w+): Load (\w+), Likelihood (\w+), Cost (\w+)", cell)
    if not match or any(level not in LEVELS for level in match.groups()[1:]):
        raise ValueError(f"Malformed score: {cell}")
    expected = severity(*match.groups()[1:])
    if match[1] != expected:
        raise ValueError(f"Expected {expected}, found {cell}")
    return expected


class Scoring(unittest.TestCase):
    def test_all_scores(self):
        # Row order: Load then Likelihood, low to high. Cost varies across columns.
        table = [
            "Minor Minor Moderate", "Minor Minor Moderate", "Moderate Moderate Serious",
            "Minor Minor Moderate", "Minor Minor Moderate", "Moderate Moderate Serious",
            "Moderate Moderate Serious", "Moderate Fatal Fatal", "Serious Fatal Fatal",
        ]
        actual = [severity(*levels) for levels in product(LEVELS, repeat=3)]
        self.assertEqual(actual, " ".join(table).split())
        self.assertEqual(Counter(actual), {"Fatal": 4, "Serious": 4, "Moderate": 11, "Minor": 8})

    def test_reject_wrong_score(self):
        with self.assertRaisesRegex(ValueError, "Expected Fatal"):
            check_row("Serious: Load high, Likelihood high, Cost medium")
        with self.assertRaisesRegex(ValueError, "Malformed"):
            check_row("Fatal: Load high, Likelihood high")

    def test_worked_reviews(self):
        text = (ROOT / "references/examples.md").read_text(encoding="utf-8")
        sections = re.split(r"^## Example \d+: ", text, flags=re.M)[1:]
        # Example 1 needs a different premise, 2 has no blocker, 3 has no repair.
        self.assertEqual(len(sections), 3)
        for number, (section, expected, count) in enumerate(
                zip(sections, ("RETHINK", "SHIP", "KILL"), (2, 3, 2)), 1):
            with self.subTest(example=number):
                findings = section.split("FINDINGS THAT SURVIVED THE GATE")[1].split("GATE LOG")[0]
                rows = [s for s in findings.splitlines() if s.startswith("|")][2:]
                self.assertEqual(len(rows), count)
                scores = [check_row(row.split("|")[-3].strip()) for row in rows]
                self.assertEqual(any(x in ("Fatal", "Serious") for x in scores), expected != "SHIP")
                self.assertRegex(section.splitlines()[0], r"\b" + expected + r"\b")
                self.assertRegex(section, r"(?m)^VERDICT: " + expected + r"\b")

    def test_ship_allows_nonblocking_findings(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertNotIn("SHIP means no objection survived", readme)
        self.assertRegex(readme, r"SHIP means .*Moderate.*Minor")
