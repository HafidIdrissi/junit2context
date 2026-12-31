"""Regression coverage for the recorded Behave 1.3.3 scenario outline."""

import contextlib
import io
import json
from pathlib import Path
import unittest
import xml.etree.ElementTree as ET

from junit2context.cli import main
from junit2context.core import parse_reports, render_markdown


REPORT = Path(__file__).parent / "fixtures" / "behave-1.3.3" / "report.xml"
TITLE = "A parcel uses the expected slots"
FAILED = [f"{TITLE} -- @1.1 Parcel sizes", f"{TITLE} -- @1.3 Parcel sizes"]


class BehaveFixtureTests(unittest.TestCase):
    def test_failed_rows_of_one_outline_keep_their_labels_and_failed_steps(self):
        failures = parse_reports([REPORT])
        self.assertEqual([failure.name for failure in failures], FAILED)
        for failure, (expected, used) in zip(failures, ((3, 1), (8, 3))):
            with self.subTest(name=failure.name):
                self.assertEqual(failure.kind, "failure")
                self.assertEqual(failure.suite, "parcels.Parcel slots")
                self.assertEqual(failure.classname, "parcels.Parcel slots")
                self.assertEqual(failure.message, f"expected {expected} slots, used {used}")
                self.assertEqual(failure.details.splitlines(), [
                    f"Failing step: Then it uses {expected} slots ... failed in 0.000s",
                    "Location: parcels.feature:7",
                    f"ASSERT FAILED: expected {expected} slots, used {used}",
                ])

    def test_briefs_leave_out_the_passing_row_and_the_captured_output(self):
        failures = parse_reports([REPORT])
        markdown = render_markdown(failures)
        self.assertIn("2 unique failure(s).", markdown)

        stdout, stderr = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
            result = main([str(REPORT), "--format", "json"])
        self.assertEqual((result, stderr.getvalue()), (0, ""))
        data = json.loads(stdout.getvalue())
        self.assertEqual(data["failure_count"], 2)
        self.assertEqual([record["name"] for record in data["failures"]], FAILED)
        self.assertEqual([record["details"] for record in data["failures"]],
                         [failure.details for failure in failures])
        for brief in (markdown, stdout.getvalue()):
            self.assertIn("Then it uses 3 slots", brief)
            self.assertIn("Then it uses 8 slots", brief)
            for left_out in ("it uses 2 slots", "captured packing note",
                             "scenario.begin", "must not become a record"):
                self.assertNotIn(left_out, brief)

    def test_export_has_the_passing_row_and_captured_output_but_no_host_data(self):
        suite = ET.parse(REPORT).getroot()
        self.assertEqual(suite.tag, "testsuite")
        self.assertEqual({key: suite.get(key) for key in ("tests", "failures", "errors", "skipped")},
                         {"tests": "3", "failures": "2", "errors": "0", "skipped": "0"})
        self.assertEqual([(case.get("name"), [child.tag for child in case]) for case in suite], [
            (FAILED[0], ["failure", "system-out"]),
            (f"{TITLE} -- @1.2 Parcel sizes", ["system-out"]),
            (FAILED[1], ["failure", "system-out"]),
        ])
        for output in suite.iter("system-out"):
            self.assertIn("captured packing note", output.text)
        for element in suite.iter():
            self.assertFalse({"hostname", "timestamp", "time"} & element.attrib.keys())


if __name__ == "__main__":
    unittest.main()
