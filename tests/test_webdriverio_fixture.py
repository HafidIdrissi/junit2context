"""Regression coverage for a recorded WebdriverIO JUnit report."""

from pathlib import Path
import unittest
import xml.etree.ElementTree as ET

from junit2context.core import parse_reports


REPORT = Path(__file__).parent / "fixtures" / "webdriverio-10.1.0" / "report.xml"


class WebdriverIOFixtureTests(unittest.TestCase):
    def test_browser_report_preserves_failure_identity_and_assertion(self):
        root = ET.parse(REPORT).getroot()
        self.assertEqual(root.get("tests"), "2")
        self.assertEqual(root.get("failures"), "1")
        self.assertEqual(root.get("errors"), "0")
        passed, failed = root.findall("testsuite/testcase")
        self.assertEqual(passed.get("name"), "opens the checkout page")
        self.assertIsNone(passed.find("failure"))

        failures = parse_reports([REPORT])
        self.assertEqual(len(failures), 1)
        failure = failures[0]
        self.assertEqual(failure.suite, "Local checkout")
        self.assertEqual(failure.classname, "local-page.Local_checkout")
        self.assertEqual(failure.name, "shows the completed state")
        self.assertEqual(failure.kind, "failure")
        self.assertEqual(failure.message, failed.find("failure").get("message"))
        self.assertIn("+ 'Processing'", failure.message)
        self.assertIn("- 'Complete'", failure.message)

        # This exporter writes the stack and WebDriver commands as captured output.
        self.assertIn("page.spec.js", failed.findtext("system-err"))
        self.assertIn("COMMAND:", failed.findtext("system-out"))
        self.assertEqual(failure.details, "")
