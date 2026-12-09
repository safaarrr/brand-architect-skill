#!/usr/bin/env python3
"""Dependency-free structural audit for an SVG logo. This is a heuristic, not a design verdict."""
import argparse
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("svg", type=Path)
    args = ap.parse_args()
    raw = args.svg.read_text(encoding="utf-8")
    try:
        root = ET.fromstring(raw)
    except ET.ParseError as exc:
        print(f"FAIL: invalid XML: {exc}")
        return 2
    if root.tag.split("}")[-1] != "svg":
        print("FAIL: root element is not <svg>")
        return 2
    vb = root.attrib.get("viewBox")
    print(f"File: {args.svg}")
    print(f"viewBox: {vb or 'MISSING'}")
    if not vb:
        print("WARN: add a viewBox for reliable scaling")
    else:
        try:
            vals = [float(x) for x in re.split(r"[ ,]+", vb.strip())]
            if len(vals) != 4 or vals[2] <= 0 or vals[3] <= 0:
                raise ValueError()
        except ValueError:
            print("FAIL: malformed or non-positive viewBox")
            return 2
    tags = {}
    for el in root.iter():
        name = el.tag.split("}")[-1]
        tags[name] = tags.get(name, 0) + 1
    print("Elements:", ", ".join(f"{k}={v}" for k, v in sorted(tags.items())))
    print("Live text elements:", tags.get("text", 0))
    print("Raster image elements:", tags.get("image", 0))
    print("Filters:", tags.get("filter", 0))
    colors = set()
    for el in root.iter():
        for key in ("fill", "stroke", "stop-color"):
            value = el.attrib.get(key)
            if value and value.lower() not in ("none", "transparent", "currentcolor"):
                colors.add(value.strip())
        style = el.attrib.get("style", "")
        for m in re.finditer(r"(?:fill|stroke|stop-color)\s*:\s*([^;]+)", style):
            colors.add(m.group(1).strip())
    print("Distinct declared paint values:", len(colors), sorted(colors))
    if tags.get("text"):
        print("WARN: convert final lettering to paths if this is a production logo master")
    if tags.get("image"):
        print("WARN: raster content may limit scalability")
    if tags.get("filter"):
        print("WARN: filters may render inconsistently in some production workflows")
    print("NOTE: inspect the rendered logo at real sizes; this script cannot judge aesthetics, similarity or trademark risk.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
