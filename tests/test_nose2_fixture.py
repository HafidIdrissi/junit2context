"""Regression coverage for the recorded nose2 0.16.0 export."""

import contextlib
import io
import json
from pathlib import Path
import unittest
import xml.etree.ElementTree as ET

from junit2context.cli import main
from junit2context.core import parse_reports, render_markdown


REPORT = Path(__file__).parent / "fixtures" / "nose2-0.16.0" / "report.xml"


class Nose2FixtureTests(unittest.TestCase):
    def test_assertion_and_setup_error_keep_kind_class_and_traceback(self):
        failure, error = parse_reports([REPORT])
        for record, kind, classname, name in (
            (failure, "failure", "sample_tests.LabelTests", "test_prints_the_postcode"),
            (error, "error", "sample_tests.ScaleTests", "test_weighs_a_parcel"),
        ):
            with self.subTest(name=name):
                self.assertEqual((record.kind, record.classname, record.name), (kind, classname, name))
                self.assertEqual(record.suite, "nose2-junit")
                self.assertEqual(record.message, "test failure")
        self.assertIn('File "sample_tests.py", line 19, in test_prints_the_postcode', failure.details)
        self.assertIn("AssertionError: 'AB1 2CE' != 'AB1 2CD'", failure.details)
        self.assertEqual(error.details.splitlines(), [
            "Traceback (most recent call last):",
            '  File "sample_tests.py", line 9, in setUp',
            '    raise RuntimeError("scale is not calibrated")',
            "RuntimeError: scale is not calibrated",
        ])

    def test_briefs_leave_out_the_skipped_and_passing_tests_and_the_logs(self):
        failures = parse_reports([REPORT])
        markdown = render_markdown(failures)
        self.assertIn("2 unique failure(s).", markdown)

        stdout, stderr = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
            result = main([str(REPORT), "--format", "json"])
        self.assertEqual((result, stderr.getvalue()), (0, ""))
        data = json.loads(stdout.getvalue())
        self.assertEqual([record["details"] for record in data["failures"]],
                         [failure.details for failure in failures])
        for brief in (markdown, stdout.getvalue()):
            self.assertIn("RuntimeError: scale is not calibrated", brief)
            for left_out in ("test_prints_in_color", "needs a color printer",
                             "test_prints_the_sender", "logged label note", "logged sender note"):
                self.assertNotIn(left_out, brief)

    def test_export_has_the_skip_and_the_logs_but_no_host_data(self):
        suite = ET.parse(REPORT).getroot()
        self.assertEqual({key: suite.get(key) for key in ("tests", "failures", "errors", "skipped")},
                         {"tests": "4", "failures": "1", "errors": "1", "skipped": "1"})
        self.assertEqual([(case.get("name"), [child.tag for child in case]) for case in suite], [
            ("test_prints_in_color", ["skipped", "system-out"]),
            ("test_prints_the_postcode", ["failure", "system-out"]),
            ("test_prints_the_sender", ["system-out"]),
            ("test_weighs_a_parcel", ["error", "system-out"]),
        ])
        self.assertEqual([output.text for output in suite.iter("system-out") if output.text],
                         ["printer: WARNING: logged label note", "printer: WARNING: logged sender note"])
        for element in suite.iter():
            self.assertFalse({"timestamp", "time"} & element.attrib.keys())


if __name__ == "__main__":
    unittest.main()
