"""Regression coverage for the recorded Robot Framework 7.5.1 xUnit export."""

import contextlib
import io
import json
from pathlib import Path
import unittest
import xml.etree.ElementTree as ET

from junit2context.cli import main
from junit2context.core import parse_reports, render_markdown


REPORT = Path(__file__).parent / "fixtures" / "robotframework-7.5.1" / "report.xml"
MESSAGE = "The label is wrong: Ada Example\nAB1 2CE != Ada Example\nAB1 2CD"


class RobotFrameworkFixtureTests(unittest.TestCase):
    def test_failed_keyword_keeps_the_test_the_suite_and_its_message(self):
        failure, = parse_reports([REPORT])
        self.assertEqual(failure.kind, "failure")
        self.assertEqual(failure.suite, "Parcels")
        self.assertEqual(failure.classname, "Parcels")
        self.assertEqual(failure.name, "Label Shows The Postcode")
        self.assertEqual(failure.message, MESSAGE)
        self.assertEqual(failure.details, "")

    def test_briefs_hold_the_whole_message_and_only_the_failed_test(self):
        markdown = render_markdown(parse_reports([REPORT]))
        self.assertIn("1 unique failure(s).", markdown)
        for part in ("The label is wrong: Ada Example AB1 2CE", "Ada Example AB1 2CD"):
            self.assertIn(part, markdown)

        stdout, stderr = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
            result = main([str(REPORT), "--format", "json"])
        self.assertEqual((result, stderr.getvalue()), (0, ""))
        data = json.loads(stdout.getvalue())
        self.assertEqual([record["message"] for record in data["failures"]], [MESSAGE])
        for brief in (markdown, stdout.getvalue()):
            self.assertIn("Label Shows The Postcode", brief)
            for left_out in ("Label Shows The Sender", "Label Is Printed In Color",
                             "needs a color printer", "Synthetic parcel checks"):
                self.assertNotIn(left_out, brief)

    def test_export_has_the_passing_and_the_skipped_test_but_no_timings(self):
        suite = ET.parse(REPORT).getroot()
        self.assertEqual(suite.tag, "testsuite")
        self.assertEqual({key: suite.get(key) for key in ("tests", "failures", "errors", "skipped")},
                         {"tests": "3", "failures": "1", "errors": "0", "skipped": "1"})
        self.assertEqual([(case.get("name"), [child.tag for child in case])
                          for case in suite.iter("testcase")], [
            ("Label Shows The Postcode", ["failure"]),
            ("Label Shows The Sender", []),
            ("Label Is Printed In Color", ["skipped"]),
        ])
        for element in suite.iter():
            self.assertFalse({"timestamp", "time"} & element.attrib.keys())


if __name__ == "__main__":
    unittest.main()
