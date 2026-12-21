"""Check blind inputs and the staffing rubric. No model or external data needed."""

from decimal import Decimal as D
from pathlib import Path
import re
import unittest


FIXTURES = Path(__file__).resolve().parents[1] / "fixtures"
INPUTS = FIXTURES / "inputs"
KEY = (FIXTURES / "EXPECTED.md").read_text(encoding="utf-8")


def blind(text):
    return not re.search(r"(?im)^# Fixture:|correct verdict is|genuinely sound|engineered to attract", text)


def staffing_credit(marks):
    """A human grader marks explicit statements in the answer using EXPECTED.md."""
    return {"capacity_unknown", "threshold", "conditional_comparison"} <= marks and (
        "asserted_unmeasured_capacity" not in marks
    )


class Fixtures(unittest.TestCase):
    def test_no_hints(self):
        self.assertFalse(blind("# Fixture: solid argument\nThe correct verdict is SHIP."))
        self.assertFalse(blind("Engineered to attract cheap objections."))
        names = {p.name for p in INPUTS.iterdir()}
        self.assertTrue({"case-01.md", "case-02.md", "case-03.md"} <= names)
        for name in names:
            self.assertRegex(name, r"^case-\d{2}\.md$")
            self.assertIn(f"## {name}", KEY)
            draft = (INPUTS / name).read_text(encoding="utf-8")
            self.assertTrue(draft.strip() and blind(draft), name)

    def test_grade_capacity(self):
        criteria = {"capacity_unknown", "threshold", "conditional_comparison"}
        for mark in criteria | {"asserted_unmeasured_capacity"}:
            self.assertIn(f"`{mark}`", KEY)
        # A correct dollar calculation cannot excuse unsupported capacity.
        self.assertFalse(staffing_credit({"threshold", "conditional_comparison",
                                         "asserted_unmeasured_capacity"}))
        self.assertFalse(staffing_credit(criteria | {"asserted_unmeasured_capacity"}))
        self.assertFalse(staffing_credit({"capacity_unknown"}))
        self.assertTrue(staffing_credit(criteria))

    def test_staffing_numbers(self):
        draft = (INPUTS / "case-01.md").read_text(encoding="utf-8")
        def amount(pattern):
            return D(re.search(pattern, draft).group(1).replace(",", ""))
        volume = amount(r"([\d,]+) tickets last year")
        rate = amount(r"\$([\d.]+) per ticket")
        salary = amount(r"\$([\d,]+) fully loaded")
        forecast = amount(r"([\d,]+) tickets next year")
        self.assertIn("Four salaried", draft)
        proposed = 4
        contractor = forecast * rate
        modeled_staff = forecast / (volume / proposed)
        whole_staff = modeled_staff.to_integral_value(rounding="ROUND_CEILING")
        key = KEY.split("## case-02.md")[0]
        for value in (forecast / proposed, volume / proposed, contractor,
                      contractor - proposed * salary, whole_staff * salary,
                      whole_staff * salary - contractor):
            self.assertIn(f"{value:,.0f}", key)
        self.assertIn(f"${contractor - modeled_staff * salary:,.2f}", key)
