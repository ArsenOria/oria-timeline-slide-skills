"""Verify the bundled local entrypoints and evidence rules."""

import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
SKILLS = {
    "audit": ROOT / "skills/timeline-milestone-audit/scripts/audit_milestones.py",
    "brief": ROOT / "skills/timeline-slide-brief/scripts/build_brief.py",
}


def point(key, when, dependencies=(), source="Log 1", status="planned"):
    return {"id": key, "label": key, "date": when, "source": source, "status": status, "depends_on": list(dependencies)}


def project(*milestones):
    return {"project": "Example pilot", "window": {"start": "2027-01-02", "end": "2027-01-20"},
            "milestones": list(milestones)}


class TestTimeline(unittest.TestCase):
    def run_skill(self, skill, path):
        return subprocess.run([sys.executable, "-B", str(SKILLS[skill]), str(path)],
                              capture_output=True, check=False)

    def evaluate(self, data, skill="audit"):
        with tempfile.TemporaryDirectory() as work:
            input_path = Path(work) / "input.json"
            input_path.write_text(json.dumps(data), encoding="utf-8")
            return self.run_skill(skill, input_path)

    def success(self, data, skill="audit"):
        result = self.evaluate(data, skill)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stderr, b"")
        return result.stdout.decode()

    def failure(self, data, expected):
        for skill in SKILLS:
            with self.subTest(skill=skill):
                result = self.evaluate(data, skill)
                self.assertEqual(result.returncode, 2)
                self.assertEqual(result.stdout, b"")
                self.assertIn(expected, result.stderr.decode())
                self.assertNotIn("Traceback", result.stderr.decode())

    def test_examples_are_exact(self):
        for fixture in ("west-quay", "east-landing"):
            for skill in SKILLS:
                with self.subTest(fixture=fixture, skill=skill):
                    result = self.run_skill(skill, ROOT / "examples" / f"{fixture}.json")
                    self.assertEqual(result.returncode, 0)
                    self.assertEqual(result.stderr, b"")
                    expected = ROOT / "examples" / f"{fixture}-{skill}.md"
                    self.assertEqual(result.stdout, expected.read_bytes())

    def test_date_both_boundaries_are_included(self):
        result = self.success(project(point("START", "2027-01-02"), point("END", "2027-01-20")))
        self.assertIn("2 ready to plot · 0 held", result)

    def test_earlier_sourced_predecessor_outside_window_supports_successor(self):
        data = project(point("PRE", "2027-01-01"), point("KEEP", "2027-01-03", ("PRE",)))
        plotted, held = self.success(data, "brief").split("## Review before plotting")
        self.assertIn("\n| `KEEP` |", plotted)
        self.assertNotIn("\n| `PRE` |", plotted)
        self.assertIn("\n| `PRE` |", held)
        self.assertIn("Outside the display window", held)

    def test_same_day_prerequisite_and_transitive_hold(self):
        data = project(point("A", "2027-01-02"), point("B", "2027-01-02", ("A",)),
                       point("C", "2027-01-03", ("B",)))
        result = self.success(data)
        self.assertIn("1 ready to plot · 2 held", result)
        self.assertIn("Same-day order with `A` needs confirmation", result)
        self.assertIn("Dependency `B` needs review", result)

    def test_independent_same_day_points_sort_by_id(self):
        data = project(point("B", "2027-01-04"), point("A", "2027-01-04"), point("AA", "2027-01-03"))
        result = self.success(data, "brief")
        self.assertLess(result.index("| `AA`"), result.index("| `A`"))
        self.assertLess(result.index("| `A`"), result.index("| `B`"))
        self.assertIn("3 ready to plot · 0 held", result)

    def test_cycles_and_self_loops_leave_independent_branch(self):
        data = project(point("A", "2027-01-03", ("B",)), point("B", "2027-01-04", ("A",)),
                       point("C", "2027-01-05", ("A",)), point("SELF", "2027-01-06", ("SELF",)),
                       point("FREE", "2027-01-07"))
        plotted, held = self.success(data, "brief").split("## Review before plotting")
        self.assertIn("1 ready to plot · 4 held", plotted)
        self.assertIn("| `FREE`", plotted)
        self.assertIn("Self-dependency `SELF`", held)
        self.assertEqual(held.count("Dependency chain is part of or waits on a cycle"), 4)

    def test_unknown_repeated_and_later_dependencies(self):
        data = project(point("PRE", "2027-01-05"), point("REV", "2027-01-03", ("PRE",)),
                       point("MISS", "2027-01-06", ("NO", "NO")))
        result = self.success(data)
        self.assertIn("Repeated dependency `NO` · Unknown dependency `NO`", result)
        self.assertIn("Dependency `PRE` has a later date", result)

    def test_null_dates_and_sources_hold_dependents(self):
        data = project(point("SOURCE", "2027-01-03", source=None), point("DATE", None),
                       point("WAIT", "2027-01-05", ("SOURCE", "DATE")))
        result = self.success(data)
        self.assertIn("0 ready to plot · 3 held", result)
        self.assertIn("Date source unrecorded", result)
        self.assertIn("Date unrecorded", result)
        self.assertIn("Dependency `SOURCE` has no sourced date", result)
        self.assertIn("Dependency `DATE` has no sourced date", result)

    def test_status_is_copied_separately_from_date(self):
        data = project(point("PAST", "2027-01-02"), point("FUTURE", "2027-01-20", status="complete"))
        result = self.success(data, "brief")
        self.assertIn("2027-01-02 | planned", result)
        self.assertIn("2027-01-20 | complete", result)

    def test_date_is_canonical_and_real(self):
        for when in ("2027-1-02", "2027-02-29", "20270102", "2027-01-02T00:00:00Z", 20270102):
            with self.subTest(when=when):
                self.failure(project(point("A", when)), "date")

    def test_window_is_positive(self):
        data = project()
        for end in ("2027-01-02", "2027-01-01"):
            data["window"]["end"] = end
            self.failure(data, "window end must be later")

    def test_duplicate_milestone_ids_rejected(self):
        self.failure(project(point("A", "2027-01-02"), point("A", "2027-01-03")), "must be unique")

    def test_invalid_status_and_scope_rejected(self):
        self.failure(project(point("A", "2027-01-02", status=True)), "status")
        self.failure(project(point("A", "2027-01-02", dependencies=("MISSING PATH",))), "dependency")
        data = project(point("A", "2027-01-02"))
        data["milestones"][0]["extra"] = "invented"
        self.failure(data, "must have these fields")

    def test_table_markup_is_literal(self):
        data = project(point("A", "2027-01-02", source="<draft>|line*1"))
        result = self.success(data, "brief")
        self.assertIn(r"&lt;draft&gt;\|line\*1", result)

    def test_empty_input_is_a_valid_record(self):
        self.assertIn("No milestones supplied.", self.success(project()))
        self.assertIn("No sourced milestones pass", self.success(project(), "brief"))

    def test_portable_helpers_are_identical(self):
        self.assertEqual(SKILLS["audit"].with_name("timeline.py").read_bytes(),
                         SKILLS["brief"].with_name("timeline.py").read_bytes())


if __name__ == "__main__":
    unittest.main()
