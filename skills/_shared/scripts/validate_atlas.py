#!/usr/bin/env python3
"""Validate the seed Evidence Atlas and its compatibility rules."""

from __future__ import annotations

import json
import sys
from datetime import date
from pathlib import Path
from typing import Any
from urllib.parse import urlparse


ATLAS_DIR = Path(__file__).resolve().parents[1] / "atlas"
REGISTRY_RULES = {
    "datasets.jsonl": {
        "required": {"id", "title", "status", "verified_on", "paper_url", "repository_url"},
        "title_field": "title",
    },
    "methods.jsonl": {
        "required": {"id", "name", "status", "verified_on", "paper_url"},
        "title_field": "name",
    },
}
VALID_STATUSES = {"seed", "reviewed", "deprecated"}


def is_url(value: str) -> bool:
    parsed = urlparse(value)
    return parsed.scheme in {"http", "https"} and bool(parsed.netloc)


def load_jsonl(path: Path) -> tuple[list[dict[str, Any]], list[str]]:
    records: list[dict[str, Any]] = []
    errors: list[str] = []
    try:
        lines = path.read_text(encoding="utf-8").splitlines()
    except OSError as exc:
        return records, [f"{path}: {exc}"]
    for line_number, raw in enumerate(lines, 1):
        if not raw.strip():
            continue
        try:
            value = json.loads(raw)
        except json.JSONDecodeError as exc:
            errors.append(f"{path}:{line_number}: invalid JSON: {exc.msg}")
            continue
        if not isinstance(value, dict):
            errors.append(f"{path}:{line_number}: record must be an object")
            continue
        value["__line__"] = line_number
        records.append(value)
    return records, errors


def validate_registry(filename: str, rules: dict[str, Any]) -> list[str]:
    path = ATLAS_DIR / filename
    records, errors = load_jsonl(path)
    identifiers: set[str] = set()
    for record in records:
        line = record.pop("__line__")
        label = f"{path}:{line}"
        missing = sorted(rules["required"] - record.keys())
        if missing:
            errors.append(f"{label}: missing required fields: {', '.join(missing)}")
        identifier = record.get("id")
        if not isinstance(identifier, str) or not identifier.strip():
            errors.append(f"{label}: id must be a non-empty string")
        elif identifier in identifiers:
            errors.append(f"{label}: duplicate id {identifier!r}")
        else:
            identifiers.add(identifier)
        title = record.get(rules["title_field"])
        if not isinstance(title, str) or not title.strip():
            errors.append(f"{label}: {rules['title_field']} must be a non-empty string")
        if record.get("status") not in VALID_STATUSES:
            errors.append(f"{label}: status must be one of {sorted(VALID_STATUSES)}")

        verified_on = record.get("verified_on")
        try:
            verified_date = date.fromisoformat(verified_on)
            if verified_date > date.today():
                errors.append(f"{label}: verified_on cannot be in the future")
        except (TypeError, ValueError):
            errors.append(f"{label}: verified_on must be YYYY-MM-DD")

        source_urls = [value for key, value in record.items() if key.endswith("_url") and value]
        if not source_urls:
            errors.append(f"{label}: at least one non-empty *_url source is required")
        elif any(not isinstance(url, str) or not is_url(url) for url in source_urls):
            errors.append(f"{label}: an *_url field contains an invalid URL")
    if not records:
        errors.append(f"{path}: registry must contain at least one record")
    return errors


def validate_compatibility_rules() -> list[str]:
    path = ATLAS_DIR / "compatibility-rules.json"
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        return [f"{path}: {exc}"]
    if not isinstance(value, list):
        return [f"{path}: root must be a list of rules"]
    errors = []
    seen: set[str] = set()
    required = {"id", "analyses", "requires", "condition", "if_missing", "if_violated", "risk"}
    for index, rule in enumerate(value, 1):
        label = f"{path}:rules[{index}]"
        if not isinstance(rule, dict):
            errors.append(f"{label}: must be an object")
            continue
        missing = sorted(required - rule.keys())
        if missing:
            errors.append(f"{label}: missing fields: {', '.join(missing)}")
        identifier = rule.get("id")
        if identifier in seen:
            errors.append(f"{label}: duplicate id {identifier!r}")
        elif isinstance(identifier, str):
            seen.add(identifier)
    return errors


def main() -> int:
    errors: list[str] = []
    for filename, rules in REGISTRY_RULES.items():
        errors.extend(validate_registry(filename, rules))
    errors.extend(validate_compatibility_rules())
    if errors:
        print("Evidence Atlas validation failed:", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1
    total = 0
    for filename in REGISTRY_RULES:
        total += sum(1 for line in (ATLAS_DIR / filename).read_text(encoding="utf-8").splitlines() if line.strip())
    print(f"Evidence Atlas valid: {total} records and compatibility rules checked.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
