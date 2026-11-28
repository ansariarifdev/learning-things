#!/usr/bin/env python3
"""Check inspect_layout output. Portable invariants plus host notes."""

import subprocess
import sys


def parse_report(text: str) -> dict:
    report = {}
    for line in text.splitlines():
        if "=" not in line:
            continue
        key, value = line.split("=", 1)
        report[key] = value
    return report


def main() -> int:
    if len(sys.argv) != 2:
        print("usage: check_output.py BINARY", file=sys.stderr)
        return 2
    completed = subprocess.run(
        [sys.argv[1]],
        check=False,
        capture_output=True,
        text=True,
    )
    if completed.returncode != 0:
        print(completed.stderr, file=sys.stderr)
        print(f"binary exited {completed.returncode}", file=sys.stderr)
        return 1
    report = parse_report(completed.stdout)
    required = [
        "endian",
        "int_bytes",
        "long_bytes",
        "pointer_bytes",
        "page_size",
        "sample_tag_offset",
        "sample_value_offset",
        "sample_size",
        "u32_0x01020304_mem",
    ]
    missing = [key for key in required if key not in report]
    if missing:
        print("missing keys:", ", ".join(missing), file=sys.stderr)
        print(completed.stdout, file=sys.stderr)
        return 1

    errors = []
    if report["endian"] not in {"little", "big"}:
        errors.append("endian")
    if int(report["int_bytes"]) != 4:
        errors.append("int_bytes")
    pointer_bytes = int(report["pointer_bytes"])
    if pointer_bytes not in {4, 8}:
        errors.append("pointer_bytes")
    page_size = int(report["page_size"])
    if page_size < 4096 or (page_size & (page_size - 1)) != 0:
        errors.append("page_size")
    if int(report["sample_tag_offset"]) != 0:
        errors.append("sample_tag_offset")
    value_offset = int(report["sample_value_offset"])
    sample_size = int(report["sample_size"])
    if value_offset < 4 or sample_size < value_offset + 4:
        errors.append("sample layout")
    if sample_size % 4 != 0:
        errors.append("sample alignment")

    native = report["u32_0x01020304_mem"]
    if report["endian"] == "little" and native != "04,03,02,01":
        errors.append("little-endian memory order")
    if report["endian"] == "big" and native != "01,02,03,04":
        errors.append("big-endian memory order")

    if errors:
        print("failed checks:", ", ".join(errors), file=sys.stderr)
        print(completed.stdout, file=sys.stderr)
        return 1
    print("ok")
    print(completed.stdout, end="" if completed.stdout.endswith("\n") else "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
