#!/usr/bin/env python3
"""Validate local assets used by the GitHub profile README."""

from __future__ import annotations

import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
README = ROOT / "README.md"

MARKDOWN_LOCAL = re.compile(r"!?(?:\[[^\]]*\])\((\.{1,2}/[^)\s]+)")
HTML_LOCAL = re.compile(r"""(?:src|href)=["'](\.{1,2}/[^"']+)["']""", re.IGNORECASE)


def main() -> int:
    if not README.is_file():
        print("ERROR: README.md is missing.")
        return 1

    content = README.read_text(encoding="utf-8")
    references = set(MARKDOWN_LOCAL.findall(content))
    references.update(HTML_LOCAL.findall(content))

    failures: list[str] = []
    for reference in sorted(references):
        # Strip a possible URL fragment/query while preserving the local path.
        local_path = reference.split("#", 1)[0].split("?", 1)[0]
        target = (ROOT / local_path).resolve()
        if ROOT.resolve() not in target.parents and target != ROOT.resolve():
            failures.append(f"Path escapes repository: {reference}")
        elif not target.is_file():
            failures.append(f"Missing local README asset: {reference}")

    svg_files = sorted((ROOT / "assets").rglob("*.svg"))
    if not svg_files:
        failures.append("No SVG assets found under assets/.")

    for svg_file in svg_files:
        try:
            root = ET.parse(svg_file).getroot()
            if root.tag.split("}")[-1].lower() != "svg":
                failures.append(f"Not an SVG document: {svg_file.relative_to(ROOT)}")
        except (ET.ParseError, OSError) as error:
            failures.append(f"Invalid SVG {svg_file.relative_to(ROOT)}: {error}")

    required_sections = ("## Selected work", "## Toolkit", "## Let's connect")
    for section in required_sections:
        if section not in content:
            failures.append(f"Required profile section is missing: {section}")

    if failures:
        print("Profile validation failed:")
        for failure in failures:
            print(f" - {failure}")
        return 1

    print(f"Profile validation passed: {len(references)} local references, "
          f"{len(svg_files)} valid SVG assets, and {len(required_sections)} key sections.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
