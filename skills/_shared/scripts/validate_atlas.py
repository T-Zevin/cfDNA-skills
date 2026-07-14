#!/usr/bin/env python3
"""Validate the seed Evidence Atlas and its compatibility rules."""

from __future__ import annotations

import json
import sys
from datetime import date, timedelta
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
    "literature.jsonl": {
        "required": {
            "id",
            "title",
            "authors",
            "year",
            "journal",
            "pmid",
            "publication_stage",
            "paper_role",
            "authority_basis",
            "primary_topic",
            "source_urls",
            "status",
            "verified_on",
            "paper_url",
        },
        "title_field": "title",
    },
}
VALID_STATUSES = {"seed", "reviewed", "deprecated"}
VALID_PAPER_ROLES = {
    "Landmark",
    "Method",
    "Independent validation",
    "Benchmark",
    "Resource",
    "Guideline",
    "Review",
    "Emerging",
}
VALID_PUBLICATION_STAGES = {"Peer-reviewed", "Preprint"}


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
    pmids: set[str] = set()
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
            if verified_date > date.today() + timedelta(days=1):
                errors.append(f"{label}: verified_on cannot be more than one day in the future")
        except (TypeError, ValueError):
            errors.append(f"{label}: verified_on must be YYYY-MM-DD")

        source_urls = [value for key, value in record.items() if key.endswith("_url") and value]
        if not source_urls:
            errors.append(f"{label}: at least one non-empty *_url source is required")
        elif any(not isinstance(url, str) or not is_url(url) for url in source_urls):
            errors.append(f"{label}: an *_url field contains an invalid URL")

        if filename == "literature.jsonl":
            year = record.get("year")
            if not isinstance(year, int) or year < 1900 or year > date.today().year:
                errors.append(f"{label}: year must be an integer between 1900 and the current year")
            pmid = record.get("pmid")
            if not isinstance(pmid, str) or not pmid.isdigit():
                errors.append(f"{label}: pmid must be a numeric string")
            elif pmid in pmids:
                errors.append(f"{label}: duplicate pmid {pmid!r}")
            else:
                pmids.add(pmid)
            if record.get("paper_role") not in VALID_PAPER_ROLES:
                errors.append(f"{label}: paper_role must be one of {sorted(VALID_PAPER_ROLES)}")
            if record.get("publication_stage") not in VALID_PUBLICATION_STAGES:
                errors.append(f"{label}: publication_stage must be one of {sorted(VALID_PUBLICATION_STAGES)}")
            authors = record.get("authors")
            if not isinstance(authors, list) or not authors or not all(isinstance(item, str) and item for item in authors):
                errors.append(f"{label}: authors must be a non-empty list of strings")
            sources = record.get("source_urls")
            if not isinstance(sources, list) or not sources or any(not isinstance(url, str) or not is_url(url) for url in sources):
                errors.append(f"{label}: source_urls must be a non-empty list of valid URLs")
    if not records:
        errors.append(f"{path}: registry must contain at least one record")
    return errors


def validate_literature_method_links() -> list[str]:
    methods, method_errors = load_jsonl(ATLAS_DIR / "methods.jsonl")
    literature, literature_errors = load_jsonl(ATLAS_DIR / "literature.jsonl")
    if method_errors or literature_errors:
        return []
    method_ids = {record.get("id") for record in methods}
    errors = []
    for record in literature:
        line = record.get("__line__")
        for method_id in record.get("method_ids", []):
            if method_id not in method_ids:
                errors.append(
                    f"{ATLAS_DIR / 'literature.jsonl'}:{line}: unknown method_id {method_id!r}"
                )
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
    errors.extend(validate_literature_method_links())
    errors.extend(validate_compatibility_rules())
    if errors:
        print("Evidence Atlas validation failed:", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1
    total = 0
    for filename in REGISTRY_RULES:
        total += sum(1 for line in (ATLAS_DIR / filename).read_text(encoding="utf-8").splitlines() if line.strip())
    print(f"Evidence Atlas valid: {total} method, dataset, and literature records plus compatibility rules checked.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
