"""Synthetic cases for recording unittest-xml-reporting subtest outcomes."""

import unittest


class ParityTests(unittest.TestCase):
    def test_even(self):
        for value in (3, 4, 5):
            with self.subTest(value=value):
                self.assertEqual(value % 2, 0, f"{value} must be even")

    @unittest.skip("synthetic skip")
    def test_skipped(self):
        self.fail("unreachable")
