#!/usr/bin/env python3
"""Check relative Markdown links under docs/, labs/, and the repository root notes."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
SCAN_ROOTS = [ROOT / "docs", ROOT / "labs", ROOT / "validation"]
ROOT_FILES = [
    ROOT / "README.md",
    ROOT / "PROGRESS.md",
    ROOT / "VALIDATION-REPORT.md",
    ROOT / "SESSION-HANDOFF.md",
    ROOT / "AUDIT-REPORT.md",
]


def check_file(path: Path, missing: list[str]) -> int:
    count = 0
    text = path.read_text(encoding="utf-8")
    for match in LINK.finditer(text):
        target = match.group(1).strip()
        if target.startswith(("http://", "https://", "mailto:")):
            continue
        if target.startswith("#"):
            continue
        path_part, _, _fragment = target.partition("#")
        if path_part == "":
            continue
        resolved = (path.parent / path_part).resolve()
        count += 1
        if not resolved.exists():
            missing.append(f"{path.relative_to(ROOT)} -> {target}")
    return count


def main() -> int:
    missing: list[str] = []
    checked = 0
    for root_file in ROOT_FILES:
        if root_file.is_file():
            checked += check_file(root_file, missing)
    for base in SCAN_ROOTS:
        if not base.exists():
            continue
        for path in base.rglob("*.md"):
            checked += check_file(path, missing)
    print(f"checked {checked} relative links")
    if missing:
        print("missing:")
        for item in missing:
            print(item)
        return 1
    print("ok")
    return 0


if __name__ == "__main__":
    sys.exit(main())
