#!/usr/bin/env python3
"""Validate the canonical cfDNA route catalog."""

from __future__ import annotations

import json
import sys
from pathlib import Path


SHARED = Path(__file__).resolve().parents[1]
ROOT = SHARED.parents[1]
CATALOG = SHARED / "routes" / "catalog.json"
DOMAIN_SKILLS = {
    "cfdna-cancer-screening",
    "cfdna-cancer-profiling",
    "cfdna-cancer-monitoring",
    "cfdna-transplant",
    "cfdna-prenatal",
    "cfdna-tissue-origin",
}
REQUIRED = {
    "id",
    "skill",
    "name",
    "applications",
    "assay",
    "signals",
    "prior_information",
    "literature_query",
}


def main() -> int:
    errors: list[str] = []
    try:
        records = json.loads(CATALOG.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"Route catalog error: {exc}", file=sys.stderr)
        return 1
    if not isinstance(records, list):
        print("Route catalog root must be a list", file=sys.stderr)
        return 1

    identifiers: set[str] = set()
    coverage = {skill: 0 for skill in DOMAIN_SKILLS}
    for number, record in enumerate(records, 1):
        if not isinstance(record, dict):
            errors.append(f"record {number}: must be an object")
            continue
        missing = sorted(REQUIRED - record.keys())
        if missing:
            errors.append(f"record {number}: missing {', '.join(missing)}")
        identifier = record.get("id")
        if not isinstance(identifier, str) or not identifier:
            errors.append(f"record {number}: id must be a non-empty string")
        elif identifier in identifiers:
            errors.append(f"duplicate route id: {identifier}")
        else:
            identifiers.add(identifier)
        skill = record.get("skill")
        if skill not in DOMAIN_SKILLS:
            errors.append(f"{identifier or number}: unknown domain skill {skill!r}")
        else:
            coverage[skill] += 1
            if not (ROOT / "skills" / skill / "SKILL.md").is_file():
                errors.append(f"{identifier}: missing skill directory {skill}")
        for field in ("applications", "signals"):
            value = record.get(field)
            if not isinstance(value, list) or not value or not all(isinstance(item, str) and item for item in value):
                errors.append(f"{identifier or number}: {field} must be a non-empty string list")
        for field in ("name", "assay", "prior_information", "literature_query"):
            if not isinstance(record.get(field), str) or not record[field].strip():
                errors.append(f"{identifier or number}: {field} must be a non-empty string")

    for skill, count in sorted(coverage.items()):
        if count == 0:
            errors.append(f"no routes registered for {skill}")
    if len(records) != 19:
        errors.append(f"expected 19 canonical routes, found {len(records)}")

    if errors:
        print("Route validation failed:", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1
    print(f"Route catalog valid: {len(records)} routes across {len(DOMAIN_SKILLS)} domain skills.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
