#!/usr/bin/env python3
"""Offline consistency checks for data and generated documents."""

import json
import sys
from pathlib import Path

from build import ROOT, load_catalog, render_csv, render_html, render_readme


def validate() -> None:
    rows = load_catalog()
    expected_json = json.dumps(rows, indent=2, ensure_ascii=False) + "\n"
    expected_readme = render_readme(rows)
    expected_html = render_html(rows)
    for name, expected in (
        ("catalog/tools.csv", render_csv(rows)),
        ("catalog/tools.json", expected_json),
        ("README.md", expected_readme),
        ("index.html", expected_html),
    ):
        actual = (ROOT / name).read_text(encoding="utf-8")
        if actual != expected:
            raise ValueError(f"Generated file out of date: {name}; run python3 scripts/build.py")
    if any("javascript:" in str(row).lower() for row in rows):
        raise ValueError("Unsafe URL or text in catalog")
    print(f"PASS: {len(rows)} entries; all fields, URLs and generated outputs are consistent")


if __name__ == "__main__":
    try:
        validate()
    except (OSError, ValueError) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        sys.exit(1)
