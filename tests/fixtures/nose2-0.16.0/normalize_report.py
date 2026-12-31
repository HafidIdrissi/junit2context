"""Remove machine and timing values from this synthetic nose2 report."""

import argparse
from pathlib import Path
import re
import xml.etree.ElementTree as ET


def normalize_report(source: Path, destination: Path) -> None:
    """Keep names, outcomes and diagnostics; drop timings and source directories."""
    tree = ET.parse(source)
    for element in tree.iter():
        for attribute in ("timestamp", "time"):
            element.attrib.pop(attribute, None)
        if element.text:
            element.text = re.sub(r'File "[^"]*[/\\]([^"/\\]+)"', r'File "\1"', element.text)
    ET.indent(tree, space="  ")
    tree.write(destination, encoding="utf-8", xml_declaration=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("destination", type=Path)
    args = parser.parse_args()
    normalize_report(args.source, args.destination)
