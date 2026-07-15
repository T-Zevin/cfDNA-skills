#!/usr/bin/env python3
"""Search the cfDNA Skills route catalog without third-party dependencies."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


CATALOG = Path(__file__).resolve().parents[1] / "routes" / "catalog.json"


def flatten(value: Any) -> str:
    if isinstance(value, dict):
        return " ".join(f"{key} {flatten(item)}" for key, item in value.items())
    if isinstance(value, list):
        return " ".join(flatten(item) for item in value)
    return "" if value is None else str(value)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--text", help="case-insensitive full-record search")
    parser.add_argument("--skill", help="filter by public skill name")
    parser.add_argument("--application", help="filter by application")
    parser.add_argument("--assay", help="filter by assay")
    parser.add_argument("--format", choices=("table", "json", "jsonl"), default="table")
    args = parser.parse_args()

    records = json.loads(CATALOG.read_text(encoding="utf-8"))
    for key, expected in (("skill", args.skill), ("applications", args.application), ("assay", args.assay)):
        if expected:
            records = [item for item in records if expected.casefold() in flatten(item.get(key)).casefold()]
    if args.text:
        records = [item for item in records if args.text.casefold() in flatten(item).casefold()]

    if args.format == "json":
        print(json.dumps(records, indent=2, ensure_ascii=False))
    elif args.format == "jsonl":
        for record in records:
            print(json.dumps(record, ensure_ascii=False, sort_keys=True))
    elif not records:
        print("No matching routes.")
    else:
        print(f"{'route':34} | {'skill':28} | name")
        print(f"{'-' * 34}-+-{'-' * 28}-+-{'-' * 48}")
        for record in records:
            print(f"{record['id'][:34]:34} | {record['skill'][:28]:28} | {record['name']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
