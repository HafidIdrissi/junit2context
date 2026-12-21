"""Record one deliberately failing sample with the optional XML runner."""

from pathlib import Path
import unittest

import xmlrunner

from sample_tests import ParityTests


if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(ParityTests)
    with Path("raw.xml").open("wb") as output:
        result = xmlrunner.XMLTestRunner(output=output, outsuffix="").run(suite)
    if result.errors or len(result.failures) != 2 or len(result.skipped) != 1:
        raise SystemExit("Unexpected sample outcomes")
