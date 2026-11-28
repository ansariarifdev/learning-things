#!/usr/bin/env python3
"""Render CURRICULUM-MANIFEST.yaml and package index pages from curriculum_data.py."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))

from curriculum_data import PACKAGES, STATUS  # noqa: E402


def yaml_escape(value: str) -> str:
    if value == "" or any(c in value for c in ":#{}[]&*!|>'\"%@`"):
        return '"' + value.replace("\\", "\\\\").replace('"', '\\"') + '"'
    return value


def lesson_status(lesson_id: str) -> str:
    return STATUS.get(lesson_id, "planned")


def render_manifest() -> str:
    lines = [
        "schema_version: 1",
        "updated: 2026-11-28",
        "source: tools/curriculum_data.py",
        "notes:",
        '  - "Statuses tested and complete require an execution record in validation/."',
        '  - "Offensive demonstrations stay inside owned labs. Weaponized exploits are out of scope."',
        "packages:",
    ]
    for package in PACKAGES:
        lines.append(f"  - id: {package['id']}")
        lines.append(f"    slug: {package['slug']}")
        lines.append(f"    title: {yaml_escape(package['title'])}")
        lines.append(f"    path: docs/{package['slug']}/index.md")
        lines.append(f"    objective: {yaml_escape(package['objective'])}")
        prereqs = package["prerequisites"]
        if prereqs:
            lines.append("    prerequisites: [" + ", ".join(prereqs) + "]")
        else:
            lines.append("    prerequisites: []")
        lines.append("    units:")
        for index, unit in enumerate(package["units"], start=1):
            unit_id = f"{package['id']}-U{index:02d}"
            lines.append(f"      - id: {unit_id}")
            lines.append(f"        slug: {unit['slug']}")
            lines.append(f"        title: {yaml_escape(unit['title'])}")
            lines.append(f"        level: {unit['level']}")
            lines.append(f"        path: docs/{package['slug']}/{unit['slug']}/")
            lab_id = f"{unit_id}-LAB"
            lines.append(f"        lab_id: {lab_id}")
            lines.append(f"        lab: {yaml_escape(unit['lab'])}")
            lines.append(f"        lab_status: {lesson_status(lab_id)}")
            lines.append("        lessons:")
            for lesson_index, lesson in enumerate(unit["lessons"], start=1):
                lesson_id = f"{unit_id}-L{lesson_index:02d}"
                path = (
                    f"docs/{package['slug']}/{unit['slug']}/{lesson['slug']}.md"
                )
                lines.append(f"          - id: {lesson_id}")
                lines.append(f"            slug: {lesson['slug']}")
                lines.append(f"            title: {yaml_escape(lesson['title'])}")
                lines.append(f"            level: {lesson['level']}")
                lines.append(f"            effort_hours: {lesson['hours']}")
                lines.append(f"            status: {lesson_status(lesson_id)}")
                lines.append(f"            path: {path}")
                lines.append(f"            summary: {yaml_escape(lesson['summary'])}")
    return "\n".join(lines) + "\n"


def lesson_file(package, unit, lesson) -> Path:
    return ROOT / "docs" / package["slug"] / unit["slug"] / f"{lesson['slug']}.md"


def package_status(package) -> str:
    statuses = []
    for index, unit in enumerate(package["units"], start=1):
        unit_id = f"{package['id']}-U{index:02d}"
        statuses.append(lesson_status(f"{unit_id}-LAB"))
        for lesson_index, _lesson in enumerate(unit["lessons"], start=1):
            statuses.append(lesson_status(f"{unit_id}-L{lesson_index:02d}"))
    if statuses and all(item == "complete" for item in statuses):
        return "complete"
    if statuses and all(item == "blocked" for item in statuses):
        return "blocked"
    if any(
        item in {"tested", "drafted", "under_review", "technically_reviewed", "complete", "blocked"}
        for item in statuses
    ):
        return "in_progress"
    return "planned"


def render_package_index(package, package_index: int) -> str:
    lines = [
        "---",
        f"title: {package['title']}",
        f"id: {package['id']}",
        f"status: {package_status(package)}",
        "---",
        f"# {package['title']}",
        "",
        package["objective"],
        "",
        "## Prerequisites",
        "",
    ]
    if package["prerequisites"]:
        for prereq in package["prerequisites"]:
            lines.append(f"- {prereq}")
    else:
        lines.append("- None. This package is an entry point.")
    lines.extend(["", "## Units", ""])
    for index, unit in enumerate(package["units"], start=1):
        unit_id = f"{package['id']}-U{index:02d}"
        lab_id = f"{unit_id}-LAB"
        lab_status = lesson_status(lab_id)
        lines.append(f"### {unit_id} {unit['title']}")
        lines.append("")
        lab_readme = ROOT / "labs" / package["slug"] / unit["slug"] / "README.md"
        val_record = ROOT / "validation" / package["slug"] / f"{unit['slug']}.md"
        lab_rel = f"../../labs/{package['slug']}/{unit['slug']}/README.md"
        val_rel = f"../../validation/{package['slug']}/{unit['slug']}.md"
        lab_text = f"[{lab_id}]({lab_rel})" if lab_readme.is_file() else lab_id
        val_text = f" | [Validation]({val_rel})" if val_record.is_file() else ""
        lines.append(f"Level {unit['level']}. Lab ({lab_text}, {lab_status}): {unit['lab']}{val_text}")
        lines.append("")
        for lesson_index, lesson in enumerate(unit["lessons"], start=1):
            lesson_id = f"{unit_id}-L{lesson_index:02d}"
            status = lesson_status(lesson_id)
            path = lesson_file(package, unit, lesson)
            rel = f"{unit['slug']}/{lesson['slug']}.md"
            if path.is_file():
                lines.append(
                    f"- [{lesson_id} {lesson['title']}]({rel}) ({status}, {lesson['hours']} h)"
                )
            else:
                lines.append(
                    f"- {lesson_id} {lesson['title']} ({status}, {lesson['hours']} h)"
                )
        lines.append("")
    lines.append("Package indexes are generated by `tools/render_curriculum.py`.")
    lines.append("")
    return "\n".join(lines)


def render_root_index() -> str:
    lines = [
        "---",
        "title: Cybersecurity engineering curriculum",
        "id: CSE-INDEX",
        "status: in_progress",
        "---",
        "# Cybersecurity engineering curriculum",
        "",
        "Professional curriculum for authorized security engineering. Generated navigation follows `CURRICULUM-MANIFEST.yaml`.",
        "",
        "Read [authorization boundaries](shared/authorization.md) and [assessment methodology](shared/assessment-methodology.md) before the packages.",
        "",
        "## Packages",
        "",
    ]
    for package in PACKAGES:
        lines.append(
            f"- [{package['id']} {package['title']}]({package['slug']}/index.md)"
        )
    lines.extend(
        [
            "",
            "## Shared references",
            "",
            "- [Glossary](glossary.md)",
            "- [References](references.md)",
            "- [Authorization](shared/authorization.md)",
            "- [Assessment methodology](shared/assessment-methodology.md)",
            "",
            "This page is generated by `tools/render_curriculum.py`.",
            "",
        ]
    )
    return "\n".join(lines)


def main() -> None:
    manifest = render_manifest()
    (ROOT / "CURRICULUM-MANIFEST.yaml").write_text(manifest, encoding="utf-8")
    docs = ROOT / "docs"
    docs.mkdir(exist_ok=True)
    (docs / "index.md").write_text(render_root_index(), encoding="utf-8")
    for index, package in enumerate(PACKAGES, start=1):
        package_dir = docs / package["slug"]
        package_dir.mkdir(parents=True, exist_ok=True)
        (package_dir / "index.md").write_text(
            render_package_index(package, index), encoding="utf-8"
        )
    print(f"wrote manifest and {len(PACKAGES)} package indexes")


if __name__ == "__main__":
    main()
