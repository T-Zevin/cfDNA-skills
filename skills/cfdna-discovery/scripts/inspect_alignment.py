#!/usr/bin/env python3
"""Inspect BAM/CRAM or a saved SAM header for cfDNA analysis readiness."""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


def run(command: list[str]) -> subprocess.CompletedProcess[str]:
    return subprocess.run(command, check=False, capture_output=True, text=True)


def parse_header(text: str) -> dict[str, Any]:
    sort_order = None
    contigs = []
    read_groups = []
    for raw in text.splitlines():
        fields = raw.rstrip().split("\t")
        tags = {field.split(":", 1)[0]: field.split(":", 1)[1] for field in fields[1:] if ":" in field}
        if fields and fields[0] == "@HD":
            sort_order = tags.get("SO")
        elif fields and fields[0] == "@SQ":
            contigs.append({"name": tags.get("SN"), "length": tags.get("LN")})
        elif fields and fields[0] == "@RG":
            read_groups.append({key: tags.get(key) for key in ("ID", "SM", "PL", "LB", "PU") if tags.get(key)})
    return {"sort_order": sort_order, "contigs": contigs, "read_groups": read_groups}


def build_findings(header: dict[str, Any], quickcheck: str, flagstat: str | None) -> list[dict[str, str]]:
    findings: list[dict[str, str]] = []
    if quickcheck == "failed":
        findings.append({"severity": "fatal", "code": "samtools_quickcheck_failed", "message": "The alignment container failed samtools quickcheck."})
    if header["sort_order"] != "coordinate":
        findings.append({"severity": "warning", "code": "not_coordinate_sorted", "message": f"Header sort order is {header['sort_order'] or 'unspecified'}, not coordinate."})
    if not header["contigs"]:
        findings.append({"severity": "fatal", "code": "no_sequence_dictionary", "message": "No @SQ sequence dictionary entries were found."})
    sample_names = sorted({group.get("SM") for group in header["read_groups"] if group.get("SM")})
    if not header["read_groups"]:
        findings.append({"severity": "warning", "code": "no_read_groups", "message": "No @RG records were found; sample and library provenance are unavailable."})
    elif not sample_names:
        findings.append({"severity": "warning", "code": "no_sample_name_in_read_groups", "message": "Read groups do not contain SM sample tags."})
    elif len(sample_names) > 1:
        findings.append({"severity": "warning", "code": "multiple_samples", "message": f"Multiple SM tags were detected: {', '.join(sample_names)}."})
    names = {contig.get("name") for contig in header["contigs"]}
    style = "chr-prefixed" if "chr1" in names else ("unprefixed" if "1" in names else "unknown")
    if style == "unknown":
        findings.append({"severity": "warning", "code": "unrecognized_contig_style", "message": "Could not recognize chr-prefixed or unprefixed canonical contigs."})
    if flagstat is None:
        findings.append({"severity": "info", "code": "flagstat_not_run", "message": "Read layout, mapping rate, duplicate rate, and pairing were not assessed."})
    return findings


def inspect(path: Path, is_header: bool, header_only: bool) -> dict[str, Any]:
    quickcheck = "not_applicable" if is_header else "not_run"
    flagstat = None
    if is_header:
        header_text = path.read_text(encoding="utf-8")
    else:
        samtools = shutil.which("samtools")
        if not samtools:
            raise RuntimeError("samtools is required for BAM/CRAM inspection; use --header-file with a saved SAM header if unavailable")
        quick = run([samtools, "quickcheck", "-v", str(path)])
        quickcheck = "passed" if quick.returncode == 0 else "failed"
        header_result = run([samtools, "view", "-H", str(path)])
        if header_result.returncode != 0:
            raise RuntimeError(header_result.stderr.strip() or "samtools could not read the alignment header")
        header_text = header_result.stdout
        if not header_only:
            flagstat_result = run([samtools, "flagstat", str(path)])
            if flagstat_result.returncode == 0:
                flagstat = flagstat_result.stdout.strip()

    header = parse_header(header_text)
    findings = build_findings(header, quickcheck, flagstat)
    fatal = any(item["severity"] == "fatal" for item in findings)
    warning = any(item["severity"] == "warning" for item in findings)
    decision = "NOT READY" if fatal else ("CONDITIONAL" if warning else "READY")
    sample_names = sorted({group.get("SM") for group in header["read_groups"] if group.get("SM")})
    contig_names = {contig.get("name") for contig in header["contigs"]}
    return {
        "artifact_type": "alignment_inspection",
        "schema_version": "1.0",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "path": str(path.resolve()),
        "decision": decision,
        "quickcheck": quickcheck,
        "header": {
            "sort_order": header["sort_order"],
            "contig_count": len(header["contigs"]),
            "contig_style": "chr-prefixed" if "chr1" in contig_names else ("unprefixed" if "1" in contig_names else "unknown"),
            "read_group_count": len(header["read_groups"]),
            "sample_names": sample_names,
        },
        "flagstat": flagstat,
        "findings": findings,
        "not_assessed": ["fragment length distribution", "end motifs", "coverage uniformity", "reference build identity"],
    }


def markdown(report: dict[str, Any]) -> str:
    header = report["header"]
    lines = [
        "# cfDNA alignment inspection",
        "",
        f"**Decision: {report['decision']}**",
        "",
        f"- File: `{report['path']}`",
        f"- Quickcheck: {report['quickcheck']}",
        f"- Sort order: {header['sort_order'] or 'unspecified'}",
        f"- Contigs: {header['contig_count']} ({header['contig_style']})",
        f"- Read groups: {header['read_group_count']}",
        f"- Sample tags: {', '.join(header['sample_names']) or 'not available'}",
        "",
        "## Findings",
        "",
    ]
    if report["findings"]:
        lines.extend(f"- **{item['severity'].upper()} · {item['code']}** — {item['message']}" for item in report["findings"])
    else:
        lines.append("- No header-level issues detected.")
    lines.extend(["", "## Not assessed", ""])
    lines.extend(f"- {item}" for item in report["not_assessed"])
    if report["flagstat"]:
        lines.extend(["", "## samtools flagstat", "", "```text", report["flagstat"], "```"])
    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("alignment", type=Path)
    parser.add_argument("--header-file", action="store_true", help="treat input as a plain-text SAM header")
    parser.add_argument("--header-only", action="store_true", help="skip flagstat for BAM/CRAM")
    parser.add_argument("--format", choices=("json", "markdown"), default="markdown")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if not args.alignment.is_file():
        print(f"error: file not found: {args.alignment}", file=sys.stderr)
        return 2
    try:
        report = inspect(args.alignment, args.header_file, args.header_only)
    except (OSError, UnicodeError, RuntimeError) as exc:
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
