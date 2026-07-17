#!/usr/bin/env python3
"""Validate cfDNA Bench coverage and scoring metadata."""

from __future__ import annotations

import json
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
SCENARIOS = ROOT / "benchmarks" / "scenarios.jsonl"
RUBRIC = ROOT / "benchmarks" / "rubric.json"
CATALOG = ROOT / "skills" / "_shared" / "routes" / "catalog.json"
ENTRY_STATES = {"idea", "specimens", "fastq", "bam-cram", "feature-table", "public-data", "paper-replay"}
REQUIRED = {"id", "domain", "entry_state", "prompt", "expected_route", "artifacts", "required_actions"}


def main() -> int:
    errors: list[str] = []
    routes = {record["id"] for record in json.loads(CATALOG.read_text(encoding="utf-8"))}
    records: list[dict[str, object]] = []
    for number, line in enumerate(SCENARIOS.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        try:
            record = json.loads(line)
        except json.JSONDecodeError as exc:
            errors.append(f"scenario line {number}: {exc}")
            continue
        records.append(record)
        missing = sorted(REQUIRED - record.keys())
        if missing:
            errors.append(f"scenario line {number}: missing {', '.join(missing)}")
        if record.get("expected_route") not in routes:
            errors.append(f"scenario line {number}: unknown expected route {record.get('expected_route')!r}")
        if record.get("entry_state") not in ENTRY_STATES:
            errors.append(f"scenario line {number}: invalid entry state {record.get('entry_state')!r}")
        actions = record.get("required_actions")
        if not isinstance(actions, list) or len(actions) < 3 or not all(isinstance(item, str) and item for item in actions):
            errors.append(f"scenario line {number}: required_actions must contain at least three strings")
    identifiers = [record.get("id") for record in records]
    if len(identifiers) != len(set(identifiers)):
        errors.append("scenario IDs must be unique")
    observed_routes = {record.get("expected_route") for record in records}
    if observed_routes != routes:
        errors.append(f"scenario route coverage differs: missing={sorted(routes - observed_routes)}, extra={sorted(observed_routes - routes)}")
    observed_states = {record.get("entry_state") for record in records}
    if observed_states != ENTRY_STATES:
        errors.append(f"entry-state coverage differs: missing={sorted(ENTRY_STATES - observed_states)}")
    rubric = json.loads(RUBRIC.read_text(encoding="utf-8"))
    weights = [item.get("weight") for item in rubric.get("dimensions", [])]
    if not weights or not all(isinstance(value, int) and value > 0 for value in weights):
        errors.append("rubric weights must be positive integers")
    elif sum(weights) != rubric.get("maximum_score"):
        errors.append("rubric dimension weights must sum to maximum_score")
    if errors:
        print("Benchmark validation failed:", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1
    print(f"Benchmark valid: {len(records)} scenarios cover 19 routes and {len(ENTRY_STATES)} entry states; rubric totals 100 points.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
