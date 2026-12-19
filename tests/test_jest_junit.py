"""Regression coverage for the recorded Jest table in tests/fixtures."""

from pathlib import Path
import unittest

from junit2context.core import parse_reports


class JestJUnitTests(unittest.TestCase):
    def test_table_rows_keep_their_own_failure_text(self):
        report = Path(__file__).parent / "fixtures" / "jest-junit-16.0.0" / "report.xml"
        failures = parse_reports([report])
        self.assertEqual(parse_reports([report, report]), failures)
        self.assertEqual(len(failures), 2)
        by_name = {failure.name: failure for failure in failures}
        for items, slots in [(2, 3), (5, 8)]:
            with self.subTest(items=items):
                failure = by_name[f"packs {items} items into {slots} slots"]
                self.assertEqual(failure.suite, "packing.test.js")
                self.assertEqual(failure.classname, "parcel sizes")
                self.assertEqual(failure.kind, "failure")
                self.assertIn(f"Expected: {slots}", failure.details)
                self.assertIn(f"Received: {items}", failure.details)
