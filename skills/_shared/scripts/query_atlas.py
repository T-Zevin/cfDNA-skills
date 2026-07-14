#!/usr/bin/env python3
"""Search the cfDNA Skills Evidence Atlas without third-party dependencies."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Iterable


ATLAS_DIR = Path(__file__).resolve().parents[1] / "atlas"
REGISTRIES = {
    "datasets": ATLAS_DIR / "datasets.jsonl",
    "literature": ATLAS_DIR / "literature.jsonl",
    "methods": ATLAS_DIR / "methods.jsonl",
}


def load_jsonl(path: Path) -> list[dict[str, Any]]:
    records: list[dict[str, Any]] = []
    with path.open(encoding="utf-8") as handle:
        for line_number, raw in enumerate(handle, 1):
            line = raw.strip()
            if not line:
                continue
            try:
                value = json.loads(line)
            except json.JSONDecodeError as exc:
                raise ValueError(f"{path}:{line_number}: {exc.msg}") from exc
            if not isinstance(value, dict):
                raise ValueError(f"{path}:{line_number}: each record must be an object")
            records.append(value)
    return records


def flatten(value: Any) -> str:
    if isinstance(value, dict):
        return " ".join(f"{key} {flatten(item)}" for key, item in value.items())
    if isinstance(value, list):
        return " ".join(flatten(item) for item in value)
    if value is None:
        return ""
    return str(value)


def get_nested(record: dict[str, Any], dotted_key: str) -> Any:
    value: Any = record
    for part in dotted_key.split("."):
        if not isinstance(value, dict) or part not in value:
            return None
        value = value[part]
    return value


def contains(value: Any, expected: str) -> bool:
    target = expected.casefold()
    if isinstance(value, list):
        return any(target in flatten(item).casefold() for item in value)
    return target in flatten(value).casefold()


def filter_records(
    records: Iterable[dict[str, Any]],
    text: str | None,
    clauses: list[tuple[str, str]],
) -> list[dict[str, Any]]:
    results = []
    for record in records:
        if text and text.casefold() not in flatten(record).casefold():
            continue
        if any(not contains(get_nested(record, key), expected) for key, expected in clauses):
            continue
        results.append(record)
    return results


def render_table(records: list[dict[str, Any]], registry: str) -> str:
    if not records:
        return "No matching records."
    if registry == "datasets":
        fields = ["id", "title", "disease", "assays", "accessions", "access"]
    elif registry == "literature":
        fields = ["year", "paper_role", "primary_topic", "authors_short", "title", "pmid"]
    else:
        fields = ["id", "name", "signal_family", "input_formats", "license", "status"]

    rows = [[flatten(record.get(field, "")).replace("\n", " ") for field in fields] for record in records]
    widths = [len(field) for field in fields]
    for row in rows:
        for index, value in enumerate(row):
            widths[index] = min(48, max(widths[index], len(value)))

    def cell(value: str, width: int) -> str:
        return (value[: width - 1] + "…" if len(value) > width else value).ljust(width)

    output = [" | ".join(cell(field, widths[index]) for index, field in enumerate(fields))]
    output.append("-+-".join("-" * width for width in widths))
    output.extend(
        " | ".join(cell(value, widths[index]) for index, value in enumerate(row)) for row in rows
    )
    return "\n".join(output)


def parse_where(values: list[str]) -> list[tuple[str, str]]:
    clauses = []
    for value in values:
        if "=" not in value:
            raise ValueError(f"invalid --where value {value!r}; expected FIELD=VALUE")
        key, expected = value.split("=", 1)
        if not key.strip() or not expected.strip():
            raise ValueError(f"invalid --where value {value!r}; expected FIELD=VALUE")
        clauses.append((key.strip(), expected.strip()))
    return clauses


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("registry", choices=sorted(REGISTRIES))
    parser.add_argument("--text", help="case-insensitive full-record text search")
    parser.add_argument(
        "--where",
        action="append",
        default=[],
        metavar="FIELD=VALUE",
        help="filter a field; dotted keys and repeated filters are supported",
    )
    parser.add_argument("--assay", help="shortcut for --where assay=VALUE")
    parser.add_argument("--disease", help="shortcut for --where disease=VALUE")
    parser.add_argument("--input-format", help="shortcut for --where input_formats=VALUE")
    parser.add_argument("--topic", help="shortcut for --where primary_topic=VALUE")
    parser.add_argument("--role", help="shortcut for --where paper_role=VALUE")
    parser.add_argument("--year", help="shortcut for --where year=VALUE")
    parser.add_argument("--format", choices=("table", "json", "jsonl"), default="table")
    args = parser.parse_args()

    try:
        clauses = parse_where(args.where)
        if args.assay:
            clauses.append(("assays", args.assay))
        if args.disease:
            field = "disease_context" if args.registry == "literature" else "disease"
            clauses.append((field, args.disease))
        if args.input_format:
            clauses.append(("input_formats", args.input_format))
        if args.topic:
            clauses.append(("primary_topic", args.topic))
        if args.role:
            clauses.append(("paper_role", args.role))
        if args.year:
            clauses.append(("year", args.year))
        records = filter_records(load_jsonl(REGISTRIES[args.registry]), args.text, clauses)
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.format == "json":
        print(json.dumps(records, ensure_ascii=False, indent=2))
    elif args.format == "jsonl":
        for record in records:
            print(json.dumps(record, ensure_ascii=False, sort_keys=True))
    else:
        print(render_table(records, args.registry))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
