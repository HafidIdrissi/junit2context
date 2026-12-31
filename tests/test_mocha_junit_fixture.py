"""Regression coverage for the recorded mocha-junit-reporter 2.2.1 export."""

import contextlib
import io
import json
from pathlib import Path
import unittest
import xml.etree.ElementTree as ET

from junit2context.cli import main
from junit2context.core import parse_reports, render_markdown


REPORT = Path(__file__).parent / "fixtures" / "mocha-junit-reporter-2.2.1" / "report.xml"
HOOK = '"before each" hook: calibrate for "weighs a small parcel"'


class MochaJunitFixtureTests(unittest.TestCase):
    def test_hook_failure_keeps_its_title_nearest_suite_and_exception(self):
        failure, = parse_reports([REPORT])
        self.assertEqual(failure.kind, "failure")
        self.assertEqual(failure.suite, "on the scale")
        self.assertEqual(failure.name, f"parcels on the scale {HOOK}")
        self.assertEqual(failure.classname, HOOK)
        self.assertEqual(failure.message, "scale is not calibrated")
        self.assertEqual(failure.details.splitlines()[:2], [
            "Error: scale is not calibrated",
            "    at Context.calibrate (parcels.test.js:12:13)",
        ])

    def test_briefs_have_no_record_for_tests_that_did_not_run_or_passed(self):
        markdown = render_markdown(parse_reports([REPORT]))
        self.assertIn("1 unique failure(s).", markdown)

        stdout, stderr = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
            result = main([str(REPORT), "--format", "json"])
        self.assertEqual((result, stderr.getvalue()), (0, ""))
        data = json.loads(stdout.getvalue())
        self.assertEqual(data["failure_count"], 1)
        self.assertEqual([record["name"] for record in data["failures"]],
                         [f"parcels on the scale {HOOK}"])
        for brief in (markdown, stdout.getvalue()):
            self.assertIn("Error: scale is not calibrated", brief)
            for left_out in ("has a label", "weighs a large parcel", "weighs a pallet",
                             "must not run"):
                self.assertNotIn(left_out, brief)

    def test_export_has_one_case_where_the_suite_counts_three_and_no_host_data(self):
        root = ET.parse(REPORT).getroot()
        self.assertEqual((root.tag, root.get("tests"), root.get("failures")),
                         ("testsuites", "4", "1"))
        self.assertEqual([(suite.get("name"), suite.get("tests"), len(suite.findall("testcase")))
                          for suite in root],
                         [("Root Suite", "0", 0), ("parcels", "1", 1), ("on the scale", "3", 1)])
        for element in root.iter():
            self.assertFalse({"hostname", "timestamp", "time"} & element.attrib.keys())
            self.assertIn(element.get("file"), (None, "parcels.test.js"))


if __name__ == "__main__":
    unittest.main()
