#!/usr/bin/env python3
"""Render a structured cfDNA Skills JSON artifact as GitHub-ready Markdown."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any


LABELS = {
    "discovery_brief": "DISCOVERY BRIEF",
    "execution_pack": "cfDNA EXECUTION PACK",
    "replay_report": "REPLAY REPORT",
}


def cell(value: Any) -> str:
    if isinstance(value, list):
        value = ", ".join(str(item) for item in value)
    elif isinstance(value, dict):
        value = json.dumps(value, ensure_ascii=False, sort_keys=True)
    return str("" if value is None else value).replace("|", "\\|").replace("\n", "<br>")


def render_table(rows: list[dict[str, Any]]) -> str:
    if not rows:
        return ""
    columns: list[str] = []
    for row in rows:
        for key in row:
            if key not in columns:
                columns.append(key)
    headings = [column.replace("_", " ").title() for column in columns]
    lines = [
        "| " + " | ".join(headings) + " |",
        "| " + " | ".join("---" for _ in columns) + " |",
    ]
    for row in rows:
        lines.append("| " + " | ".join(cell(row.get(column, "")) for column in columns) + " |")
    return "\n".join(lines)


def validate_document(document: Any) -> dict[str, Any]:
    if not isinstance(document, dict):
        raise ValueError("input root must be an object")
    artifact_type = document.get("artifact_type")
    if artifact_type not in LABELS:
        raise ValueError(f"artifact_type must be one of {', '.join(LABELS)}")
    if not document.get("title"):
        raise ValueError("title is required")
    if not isinstance(document.get("sections", []), list):
        raise ValueError("sections must be a list")
    return document


def render(document: dict[str, Any]) -> str:
    label = LABELS[document["artifact_type"]]
    title = cell(document["title"])
    subtitle = cell(document.get("subtitle", "Evidence-grounded decision artifact"))
    decision = cell(document.get("decision", "Review required"))
    summary = cell(document.get("summary", ""))

    output = [
        f"# {title}",
        "",
        f"**cfDNA Skills · {label}**",
        "",
        f"*{subtitle}*",
        "",
        f"> **Decision:** {decision}",
    ]
    if summary:
        output.extend(["", summary])

    metadata = [{"field": "Artifact type", "value": label}]
    for field, display in (
        ("route_id", "Route ID"),
        ("handoff_skill", "Handoff skill"),
        ("source", "Source"),
    ):
        if document.get(field):
            metadata.append({"field": display, "value": document[field]})
    output.extend(["", "## Artifact", "", render_table(metadata)])

    badges = document.get("badges", [])
    if isinstance(badges, list) and badges:
        snapshot = [
            {"item": badge.get("label", ""), "value": badge.get("value", "")}
            for badge in badges
            if isinstance(badge, dict)
        ]
        output.extend(["", "## Snapshot", "", render_table(snapshot)])

    sections = document.get("sections", [])
    for number, section in enumerate(sections, 1):
        if not isinstance(section, dict):
            continue
        heading = cell(section.get("heading", f"Section {number}"))
        output.extend(["", f"## {number}. {heading}"])
        text = section.get("text")
        if text:
            output.extend(["", cell(text)])
        rows = section.get("rows", [])
        if isinstance(rows, list) and rows:
            output.extend(["", render_table([row for row in rows if isinstance(row, dict)])])

    output.extend(
        [
            "",
            "---",
            "",
            "*Structured by cfDNA Skills · routes, evidence, checkpoints, and provenance in one research artifact.*",
            "",
        ]
    )
    return "\n".join(output)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="artifact JSON file")
    parser.add_argument("output", type=Path, help="Markdown destination ending in .md")
    args = parser.parse_args()
    try:
        if args.output.suffix.casefold() != ".md":
            raise ValueError("output must use the .md extension")
        document = validate_document(json.loads(args.input.read_text(encoding="utf-8")))
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(render(document), encoding="utf-8")
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    print(f"Rendered {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
