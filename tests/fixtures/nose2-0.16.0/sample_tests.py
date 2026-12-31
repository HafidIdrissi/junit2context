"""Synthetic parcel tests: a setup error, an assertion failure and a skip."""

import logging
import unittest


class ScaleTests(unittest.TestCase):
    def setUp(self):
        raise RuntimeError("scale is not calibrated")

    def test_weighs_a_parcel(self):
        self.fail("must not run after the setup error")


class LabelTests(unittest.TestCase):
    def test_prints_the_postcode(self):
        print("printed label note")
        logging.getLogger("printer").warning("logged label note")
        self.assertEqual("AB1 2CE", "AB1 2CD")

    def test_prints_the_sender(self):
        logging.getLogger("printer").warning("logged sender note")

    @unittest.skip("needs a color printer")
    def test_prints_in_color(self):
        self.fail("must not run")
