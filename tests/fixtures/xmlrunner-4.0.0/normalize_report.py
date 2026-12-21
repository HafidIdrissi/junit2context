"""Normalize this synthetic sample after generating raw.xml in this directory."""

from pathlib import Path
import xml.etree.ElementTree as ET


if __name__ == "__main__":
    tree = ET.parse("raw.xml")
    source = str(Path("sample_tests.py").resolve())
    for element in tree.iter():
        for name in ("time", "timestamp", "hostname"):
            element.attrib.pop(name, None)
        if element.tag == "failure" and element.text:
            element.text = element.text.replace(source, "sample_tests.py")
    ET.indent(tree, space="  ")
    tree.write("report.xml", encoding="utf-8", xml_declaration=True)
