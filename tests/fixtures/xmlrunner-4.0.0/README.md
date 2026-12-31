# Recorded unittest-xml-reporting subtests

This fixture records [unittest-xml-reporting](https://github.com/xmlrunner/unittest-xml-reporting#limited-support-for-unittesttestcasesubtest)
4.0.0 with CPython 3.13.5 and lxml 6.2.1 on Linux arm64. It describes this
export only. The ordinary tests read `report.xml` with the standard library.

## Reproduce

For regeneration only, in an isolated environment with this Python version,
start at the repository root:

```sh
python3 -m pip install unittest-xml-reporting==4.0.0 lxml==6.2.1
cd tests/fixtures/xmlrunner-4.0.0
python3 generate.py
python3 normalize_report.py
```

`generate.py` loads only `sample_tests.ParityTests`. It passes a binary file
as `output` to `xmlrunner.XMLTestRunner` and sets `outsuffix=""` to avoid a
date in the suite name. All other runner options use their defaults.
The expected console output is `Ran 2 tests` and `FAILED (failures=2, skipped=1)`.
The generator exits successfully for these deliberate outcomes.

The only input to normalization is the entire generated `raw.xml`. Do not
commit the raw file. The script strips timing and host attributes, replaces
the absolute filename of the sample in its traceback with `sample_tests.py`
and reserializes with ElementTree. The export contains no captured streams
or environment properties. No manual edits were made to the XML.

## What is counted

There are two methods. One checks 3, 4 and 5 in separate subtests. The
other is skipped. This runner emits two failed cases with distinct parameter
names and one skipped case, so the suite says `tests="3"`. The successful
value 4 has no separate XML record. Only the two failure elements should
reach the brief, each with its own traceback.

From the repository root, without the optional exporter:

```sh
PYTHONPATH=src python3 -m unittest discover -s tests -p test_xmlrunner_fixture.py -v
PYTHONPATH=src python3 -m unittest discover -s tests -v
```
