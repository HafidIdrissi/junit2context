"""Regression coverage for the recorded unittest-xml-reporting 4.0.0 export."""

import contextlib
import io
import json
from pathlib import Path
import unittest
import xml.etree.ElementTree as ET

from junit2context.cli import main
from junit2context.core import parse_reports, render_markdown


REPORT = Path(__file__).parent / "fixtures" / "xmlrunner-4.0.0" / "report.xml"


class XmlrunnerFixtureTests(unittest.TestCase):
    def test_failing_subtests_keep_their_parameters_and_tracebacks(self):
        failures = parse_reports([REPORT])
        self.assertEqual([item.name for item in failures],
                         ["test_even (value=3)", "test_even (value=5)"])
        for item, value in zip(failures, (3, 5)):
            with self.subTest(value=value):
                self.assertEqual(item.kind, "failure")
                self.assertEqual(item.suite, "sample_tests.ParityTests")
                self.assertEqual(item.classname, "sample_tests.ParityTests")
                self.assertEqual(item.message, f"1 != 0 : {value} must be even")
                self.assertIn('File "sample_tests.py", line 10, in test_even', item.details)
                self.assertIn("self.assertEqual(value % 2, 0", item.details)
                self.assertTrue(item.details.endswith(f"AssertionError: {item.message}"))

    def test_briefs_do_not_turn_the_suite_total_into_failure_records(self):
        failures = parse_reports([REPORT])
        markdown = render_markdown(failures)
        self.assertIn("2 unique failure(s).", markdown)
        for value in (3, 5):
            self.assertIn(rf"test\_even \(value={value}\)", markdown)
            self.assertIn(f"{value} must be even", markdown)
        self.assertNotIn("value=4", markdown)
        self.assertNotIn(r"test\_skipped", markdown)

        stdout, stderr = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
            result = main([str(REPORT), "--format", "json"])
        self.assertEqual((result, stderr.getvalue()), (0, ""))
        data = json.loads(stdout.getvalue())
        self.assertEqual(data["failure_count"], 2)
        self.assertEqual([record["name"] for record in data["failures"]],
                         ["test_even (value=3)", "test_even (value=5)"])
        self.assertEqual([record["details"] for record in data["failures"]],
                         [item.details for item in failures])

    def test_export_has_no_separate_pass_or_machine_metadata(self):
        root = ET.parse(REPORT).getroot()
        suite = root.find("testsuite")
        self.assertIsNotNone(suite)
        self.assertEqual({k: suite.get(k) for k in ("tests", "failures", "errors", "skipped")},
                         {"tests": "3", "failures": "2", "errors": "0", "skipped": "1"})
        self.assertEqual([(case.get("name"), [child.tag for child in case])
                          for case in suite.findall("testcase")],
                         [("test_even (value=3)", ["failure"]),
                          ("test_even (value=5)", ["failure"]),
                          ("test_skipped", ["skipped"])])
        for element in root.iter():
            self.assertFalse({"time", "hostname", "timestamp"} & element.attrib.keys())
            self.assertNotIn(element.tag, ("system-out", "system-err", "properties"))
        for failure in suite.iter("failure"):
            self.assertEqual([line.strip() for line in failure.text.splitlines()
                              if line.strip().startswith("File ")],
                             ['File "sample_tests.py", line 10, in test_even'])


if __name__ == "__main__":
    unittest.main()
