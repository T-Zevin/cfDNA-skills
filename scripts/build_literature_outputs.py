#!/usr/bin/env python3
"""Build the public literature tables and BibTeX library from the Atlas registry."""

from __future__ import annotations

import argparse
import csv
import io
import json
import re
import sys
from collections import Counter
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "skills" / "_shared" / "atlas" / "literature.jsonl"
OUTPUT_DIR = ROOT / "literature"

TSV_FIELDS = [
    "id",
    "title",
    "authors_short",
    "authors",
    "year",
    "journal",
    "doi",
    "pmid",
    "pmcid",
    "publication_stage",
    "paper_role",
    "authority_basis",
    "primary_topic",
    "topic_tags",
    "applications",
    "disease_context",
    "biospecimen",
    "assays",
    "method_ids",
    "code_url",
    "data_accession",
    "data_url",
    "paper_url",
    "status",
    "verified_on",
]


def load_records() -> list[dict[str, Any]]:
    records = []
    for line_number, raw in enumerate(SOURCE.read_text(encoding="utf-8").splitlines(), 1):
        if not raw.strip():
            continue
        value = json.loads(raw)
        if not isinstance(value, dict):
            raise ValueError(f"{SOURCE}:{line_number}: record must be an object")
        records.append(value)
    return records


def flatten(value: Any) -> str:
    if isinstance(value, list):
        return "; ".join(str(item) for item in value)
    if value is None:
        return ""
    return str(value)


def make_tsv(records: list[dict[str, Any]]) -> str:
    buffer = io.StringIO(newline="")
    writer = csv.DictWriter(buffer, fieldnames=TSV_FIELDS, delimiter="\t", lineterminator="\n")
    writer.writeheader()
    for record in sorted(records, key=lambda item: (-item["year"], item["authors_short"], item["pmid"])):
        writer.writerow({field: flatten(record.get(field, "")) for field in TSV_FIELDS})
    return buffer.getvalue()


def md_escape(value: Any) -> str:
    return flatten(value).replace("|", "\\|").replace("\n", " ")


def make_markdown(records: list[dict[str, Any]]) -> str:
    roles = Counter(record["paper_role"] for record in records)
    topics = Counter(record["primary_topic"] for record in records)
    lines = [
        "# Curated cfDNA Literature Index",
        "",
        f"**{len(records)} reviewed records** spanning {min(item['year'] for item in records)}–{max(item['year'] for item in records)}. "
        "This view is generated from the canonical Evidence Atlas registry.",
        "",
        "## Collection at a glance",
        "",
        "| Paper role | Records |",
        "|---|---:|",
    ]
    lines.extend(f"| {md_escape(role)} | {count} |" for role, count in sorted(roles.items()))
    lines.extend(["", "| Primary topic | Records |", "|---|---:|"])
    lines.extend(f"| {md_escape(topic)} | {count} |" for topic, count in sorted(topics.items()))
    lines.extend(
        [
            "",
            "## Literature",
            "",
            "| Year | Role | Primary topic | Study | Assay | Links |",
            "|---:|---|---|---|---|---|",
        ]
    )
    for record in sorted(records, key=lambda item: (-item["year"], item["authors_short"], item["pmid"])):
        study = f"**{md_escape(record['title'])}**<br>{md_escape(record['authors_short'])} · {md_escape(record['journal'])}"
        links = [f"[Paper]({record['paper_url']})", f"[PubMed](https://pubmed.ncbi.nlm.nih.gov/{record['pmid']}/)"]
        if record.get("code_url"):
            links.append(f"[Code]({record['code_url']})")
        if record.get("data_url"):
            links.append(f"[Data]({record['data_url']})")
        lines.append(
            "| "
            + " | ".join(
                [
                    str(record["year"]),
                    md_escape(record["paper_role"]),
                    md_escape(record["primary_topic"]),
                    study,
                    md_escape(record["assays"]),
                    " · ".join(links),
                ]
            )
            + " |"
        )
    lines.extend(
        [
            "",
            "---",
            "",
            "Machine-readable source: [`skills/_shared/atlas/literature.jsonl`](../skills/_shared/atlas/literature.jsonl). "
            "Tabular and reference-manager exports: [`cfdna-literature-index.tsv`](cfdna-literature-index.tsv), "
            "[`cfdna-literature-index.xlsx`](cfdna-literature-index.xlsx), and [`references.bib`](references.bib).",
            "",
        ]
    )
    return "\n".join(lines)


def bib_escape(value: str) -> str:
    return value.replace("\\", "\\textbackslash{}")


def make_key(record: dict[str, Any]) -> str:
    surname = re.sub(r"[^a-z0-9]", "", record["authors"][0].split()[0].casefold())
    return f"{surname}{record['year']}_{record['pmid']}"


def make_bibtex(records: list[dict[str, Any]]) -> str:
    blocks = []
    for record in sorted(records, key=lambda item: (item["authors_short"], item["year"], item["pmid"])):
        fields = [
            ("title", "{" + bib_escape(record["title"]) + "}"),
            ("author", "{" + " and ".join(bib_escape(item) for item in record["authors"]) + "}"),
            ("journal", "{" + bib_escape(record["journal"]) + "}"),
            ("year", "{" + str(record["year"]) + "}"),
            ("pmid", "{" + record["pmid"] + "}"),
            ("url", "{" + record["paper_url"] + "}"),
        ]
        if record.get("doi"):
            fields.insert(4, ("doi", "{" + record["doi"] + "}"))
        body = ",\n".join(f"  {key} = {value}" for key, value in fields)
        blocks.append(f"@article{{{make_key(record)},\n{body}\n}}")
    return "\n\n".join(blocks) + "\n"


def build_outputs(records: list[dict[str, Any]]) -> dict[Path, str]:
    return {
        OUTPUT_DIR / "cfdna-literature-index.tsv": make_tsv(records),
        OUTPUT_DIR / "cfdna-literature-index.md": make_markdown(records),
        OUTPUT_DIR / "references.bib": make_bibtex(records),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="fail if generated outputs are stale")
    args = parser.parse_args()
    try:
        records = load_records()
        outputs = build_outputs(records)
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    stale = []
    for path, content in outputs.items():
        if args.check:
            if not path.exists() or path.read_text(encoding="utf-8") != content:
                stale.append(path.relative_to(ROOT))
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8")

    if stale:
        print("Generated literature outputs are stale:", file=sys.stderr)
        for path in stale:
            print(f"- {path}", file=sys.stderr)
        return 1
    action = "Verified" if args.check else "Built"
    print(f"{action} {len(outputs)} literature outputs from {len(records)} records.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
