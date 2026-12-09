#!/usr/bin/env python3
"""Create simple black, white and monochrome SVG variants from a master SVG."""
import argparse
import re
import xml.etree.ElementTree as ET
from pathlib import Path

PAINT = re.compile(r'\b(fill|stroke|stop-color)\s*=\s*("|')(.*?)\2', re.I)
CSS_PAINT = re.compile(r'\b(fill|stroke|stop-color)\s*:\s*([^;}"\']+)', re.I)

def recolor(source, color):
    def replace_attr(m):
        value = m.group(3).strip()
        if value.lower() in ("none", "transparent") or value.lower().startswith("url("):
            return m.group(0)
        return f'{m.group(1)}="{color}"'
    out = PAINT.sub(replace_attr, source)
    out = CSS_PAINT.sub(lambda m: f"{m.group(1)}:{color}", out)
    return out

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("master", type=Path)
    ap.add_argument("--out-dir", type=Path, default=None)
    ap.add_argument("--mono", action="append", default=[], help="extra color, e.g. #123456")
    args = ap.parse_args()
    source = args.master.read_text(encoding="utf-8")
    try:
        ET.fromstring(source)
    except ET.ParseError as exc:
        raise SystemExit(f"Invalid SVG: {exc}")
    out = args.out_dir or args.master.parent
    out.mkdir(parents=True, exist_ok=True)
    stem = args.master.stem
    variants = [("black", "#000000"), ("white", "#ffffff")]
    for color in args.mono:
        if not re.fullmatch(r"#[0-9a-fA-F]{3}(?:[0-9a-fA-F]{3})?", color):
            raise SystemExit(f"Invalid hex color: {color}")
        variants.append(("mono-" + color.lstrip("#").lower(), color))
    for suffix, color in variants:
        dest = out / f"{stem}-{suffix}.svg"
        dest.write_text(recolor(source, color), encoding="utf-8")
        print(dest)
    print("Review every export visually. Recoloring is mechanical and may break white cut-outs or complex SVG styling.")

if __name__ == "__main__":
    main()
