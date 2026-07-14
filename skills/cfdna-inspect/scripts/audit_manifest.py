#!/usr/bin/env python3
"""Audit a cfDNA sample manifest for design leakage and missing metadata."""

from __future__ import annotations

import argparse
import csv
import json
import math
import sys
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


ALIASES = {
    "sample_id": {"sample_id", "sample", "sampleid", "library_id", "library"},
    "group": {"group", "class", "label", "status", "condition", "phenotype"},
    "participant_id": {"participant_id", "participant", "patient_id", "patient", "subject_id", "subject"},
    "split": {"split", "set", "partition", "cohort_role"},
    "batch": {"batch", "sequencing_batch", "library_batch", "plate", "run_id", "run"},
    "age": {"age", "age_years"},
    "sex": {"sex", "gender"},
    "read_length": {"read_length", "readlen", "read_length_bp"},
    "layout": {"layout", "read_layout", "paired_end", "paired"},
    "genome_build": {"genome_build", "reference", "reference_build", "assembly"},
    "library_protocol": {"library_protocol", "library_prep", "protocol", "kit"},
    "collection_tube": {"collection_tube", "blood_tube", "tube"},
    "processing_time": {"processing_time", "processing_delay", "time_to_plasma"},
}
TECHNICAL_FIELDS = ("read_length", "layout", "genome_build", "library_protocol")


def normalize(value: str) -> str:
    return "_".join(value.strip().casefold().replace("-", "_").split())


def detect_delimiter(path: Path) -> str:
    if path.suffix.casefold() == ".tsv":
        return "\t"
    sample = path.read_text(encoding="utf-8-sig")[:8192]
    try:
        return csv.Sniffer().sniff(sample, delimiters=",\t;").delimiter
    except csv.Error:
        return ","


def load_manifest(path: Path) -> tuple[list[dict[str, str]], dict[str, str]]:
    delimiter = detect_delimiter(path)
    with path.open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle, delimiter=delimiter)
        if reader.fieldnames is None:
            raise ValueError("manifest has no header")
        canonical = {}
        normalized_headers = {normalize(header): header for header in reader.fieldnames}
        for field, aliases in ALIASES.items():
            for alias in aliases:
                if normalize(alias) in normalized_headers:
                    canonical[field] = normalized_headers[normalize(alias)]
                    break
        rows = [{key: (value or "").strip() for key, value in row.items()} for row in reader]
    return rows, canonical


def add_issue(issues: list[dict[str, Any]], severity: str, code: str, message: str, evidence: Any = None) -> None:
    issue = {"severity": severity, "code": code, "message": message}
    if evidence is not None:
        issue["evidence"] = evidence
    issues.append(issue)


def numeric(values: list[str]) -> list[float]:
    result = []
    for value in values:
        if not value:
            continue
        try:
            result.append(float(value))
        except ValueError:
            continue
    return result


def standardised_mean_difference(a: list[float], b: list[float]) -> float | None:
    if len(a) < 2 or len(b) < 2:
        return None
    mean_a, mean_b = sum(a) / len(a), sum(b) / len(b)
    var_a = sum((value - mean_a) ** 2 for value in a) / (len(a) - 1)
    var_b = sum((value - mean_b) ** 2 for value in b) / (len(b) - 1)
    pooled = math.sqrt((var_a + var_b) / 2)
    return 0.0 if pooled == 0 else (mean_a - mean_b) / pooled


def audit(path: Path) -> dict[str, Any]:
    rows, columns = load_manifest(path)
    issues: list[dict[str, Any]] = []
    if not rows:
        add_issue(issues, "fatal", "empty_manifest", "The manifest contains no sample rows.")
    for required in ("sample_id", "group"):
        if required not in columns:
            add_issue(issues, "fatal", f"missing_{required}", f"No column recognized as {required}.")

    if "sample_id" in columns:
        identifiers = [row[columns["sample_id"]] for row in rows]
        missing = sum(not value for value in identifiers)
        duplicates = sorted(value for value, count in Counter(identifiers).items() if value and count > 1)
        if missing:
            add_issue(issues, "fatal", "missing_sample_ids", f"{missing} rows have an empty sample identifier.")
        if duplicates:
            add_issue(issues, "fatal", "duplicate_sample_ids", "Sample identifiers are not unique.", duplicates)

    group_counts: Counter[str] = Counter()
    if "group" in columns:
        group_counts = Counter(row[columns["group"]] or "<missing>" for row in rows)
        if len([group for group in group_counts if group != "<missing>"]) < 2:
            add_issue(issues, "fatal", "single_group", "At least two non-empty outcome groups are required for comparison.")
        nonzero = [count for group, count in group_counts.items() if group != "<missing>"]
        if len(nonzero) >= 2 and min(nonzero) / max(nonzero) < 0.25:
            add_issue(issues, "warning", "group_imbalance", "The smallest group has fewer than 25% of the samples in the largest group.", dict(group_counts))

    if all(field in columns for field in ("batch", "group")):
        batch_groups: dict[str, set[str]] = defaultdict(set)
        for row in rows:
            if row[columns["batch"]] and row[columns["group"]]:
                batch_groups[row[columns["batch"]]].add(row[columns["group"]])
        if len(batch_groups) > 1 and all(len(groups) == 1 for groups in batch_groups.values()):
            add_issue(issues, "fatal", "perfect_batch_outcome_confounding", "Every observed batch contains only one outcome group.", {key: sorted(value) for key, value in batch_groups.items()})

    if all(field in columns for field in ("participant_id", "split")):
        participant_splits: dict[str, set[str]] = defaultdict(set)
        for row in rows:
            participant = row[columns["participant_id"]]
            split = row[columns["split"]]
            if participant and split:
                participant_splits[participant].add(split)
        leaked = sorted(participant for participant, splits in participant_splits.items() if len(splits) > 1)
        if leaked:
            add_issue(issues, "fatal", "participant_split_leakage", "Participants occur in more than one model split.", leaked)
    elif "split" in columns and "participant_id" not in columns:
        add_issue(issues, "warning", "participant_id_unavailable", "A split column exists but participant-level leakage cannot be checked.")

    if all(field in columns for field in ("age", "group")) and len(group_counts) == 2:
        groups = [group for group in group_counts if group != "<missing>"]
        if len(groups) == 2:
            values = {
                group: numeric([row[columns["age"]] for row in rows if row[columns["group"]] == group])
                for group in groups
            }
            smd = standardised_mean_difference(values[groups[0]], values[groups[1]])
            if smd is not None and abs(smd) >= 0.5:
                add_issue(issues, "warning", "age_imbalance", f"Absolute age standardized mean difference is {abs(smd):.2f}.", {"groups": groups, "smd": smd})

    missing_technical = [field for field in TECHNICAL_FIELDS if field not in columns]
    if missing_technical:
        add_issue(issues, "warning", "missing_technical_metadata", "Technical compatibility cannot be fully judged.", missing_technical)
    missing_preanalytical = [field for field in ("collection_tube", "processing_time") if field not in columns]
    if missing_preanalytical:
        add_issue(issues, "info", "missing_preanalytical_metadata", "Pre-analytical bias cannot be fully judged.", missing_preanalytical)

    severity_counts = Counter(issue["severity"] for issue in issues)
    decision = "NOT READY" if severity_counts["fatal"] else ("CONDITIONAL" if severity_counts["warning"] else "READY")
    return {
        "artifact_type": "manifest_audit",
        "schema_version": "1.0",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "manifest": str(path.resolve()),
        "sample_count": len(rows),
        "recognized_columns": columns,
        "group_counts": dict(group_counts),
        "decision": decision,
        "severity_counts": dict(severity_counts),
        "issues": issues,
    }


def markdown(report: dict[str, Any]) -> str:
    lines = [
        "# cfDNA manifest audit",
        "",
        f"**Decision: {report['decision']}**",
        "",
        f"- Samples: {report['sample_count']}",
        f"- Groups: `{json.dumps(report['group_counts'], ensure_ascii=False)}`",
        f"- Recognized columns: `{json.dumps(report['recognized_columns'], ensure_ascii=False)}`",
        "",
        "## Findings",
        "",
    ]
    if not report["issues"]:
        lines.append("- No structural issues detected by this audit.")
    for issue in report["issues"]:
        lines.append(f"- **{issue['severity'].upper()} · {issue['code']}** — {issue['message']}")
    lines.extend(["", "> This audit checks manifest structure and obvious design risks; it is not a substitute for inspecting the underlying sequencing data.", ""])
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    parser.add_argument("--format", choices=("json", "markdown"), default="markdown")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if not args.manifest.is_file():
        print(f"error: file not found: {args.manifest}", file=sys.stderr)
        return 2
    try:
        report = audit(args.manifest)
    except (OSError, ValueError, csv.Error) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    output = json.dumps(report, ensure_ascii=False, indent=2) + "\n" if args.format == "json" else markdown(report)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(output, encoding="utf-8")
        print(f"Wrote {args.output}")
    else:
        print(output, end="")
    return 1 if report["decision"] == "NOT READY" else 0


if __name__ == "__main__":
    raise SystemExit(main())
