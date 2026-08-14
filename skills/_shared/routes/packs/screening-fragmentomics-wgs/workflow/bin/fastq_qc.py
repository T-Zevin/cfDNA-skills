#!/usr/bin/env python3
"""Deterministic, dependency-free FASTQ QC for the fragmentomics Route Pack."""

from __future__ import annotations

import argparse
import csv
import gzip
import hashlib
import html
import json
import statistics
import sys
from collections import Counter
from pathlib import Path
from typing import Iterator, TextIO


ROUTE_ID = "screening-fragmentomics-wgs"
ROUTE_VERSION = "0.1.0"
REQUIRED_COLUMNS = {
    "sample_id",
    "participant_id",
    "group",
    "batch",
    "fastq_r1",
    "fastq_r2",
}
COLORS = ("#2357A6", "#D97706", "#0F766E", "#7C3AED", "#BE123C", "#4D7C0F")


class FastqError(ValueError):
    """Raised when an input does not satisfy the FASTQ contract."""


def open_text(path: Path) -> TextIO:
    if path.suffix.casefold() == ".gz":
        return gzip.open(path, "rt", encoding="utf-8", newline="")
    return path.open("r", encoding="utf-8", newline="")


def records(handle: TextIO, label: str) -> Iterator[tuple[str, str, str]]:
    number = 0
    while True:
        header = handle.readline()
        if not header:
            return
        sequence = handle.readline()
        separator = handle.readline()
        quality = handle.readline()
        number += 1
        if not sequence or not separator or not quality:
            raise FastqError(f"{label}: incomplete FASTQ record {number}")
        header = header.rstrip("\r\n")
        sequence = sequence.rstrip("\r\n").upper()
        separator = separator.rstrip("\r\n")
        quality = quality.rstrip("\r\n")
        if not header.startswith("@"):
            raise FastqError(f"{label}: record {number} header does not start with @")
        if not separator.startswith("+"):
            raise FastqError(f"{label}: record {number} separator does not start with +")
        if len(sequence) != len(quality):
            raise FastqError(f"{label}: record {number} sequence and quality lengths differ")
        if not sequence:
            raise FastqError(f"{label}: record {number} has an empty sequence")
        yield header, sequence, quality


def inspect_fastq(path: Path, max_reads: int | None) -> dict[str, object]:
    read_count = 0
    bases = gc = ns = q20 = q30 = quality_sum = 0
    lengths: list[int] = []
    cycle_quality_sum: list[int] = []
    cycle_base_count: list[int] = []
    with open_text(path) as handle:
        for _, sequence, quality_string in records(handle, path.name):
            if max_reads is not None and read_count >= max_reads:
                break
            qualities = [ord(character) - 33 for character in quality_string]
            if any(value < 0 or value > 93 for value in qualities):
                raise FastqError(f"{path.name}: quality values are outside Phred+33 range")
            length = len(sequence)
            read_count += 1
            bases += length
            gc += sequence.count("G") + sequence.count("C")
            ns += sequence.count("N")
            quality_sum += sum(qualities)
            q20 += sum(value >= 20 for value in qualities)
            q30 += sum(value >= 30 for value in qualities)
            lengths.append(length)
            if len(cycle_quality_sum) < length:
                extension = length - len(cycle_quality_sum)
                cycle_quality_sum.extend([0] * extension)
                cycle_base_count.extend([0] * extension)
            for index, value in enumerate(qualities):
                cycle_quality_sum[index] += value
                cycle_base_count[index] += 1
    if read_count == 0:
        raise FastqError(f"{path.name}: no FASTQ records found")
    return {
        "reads": read_count,
        "bases": bases,
        "mean_read_length": round(bases / read_count, 3),
        "min_read_length": min(lengths),
        "max_read_length": max(lengths),
        "gc_pct": round(100 * gc / bases, 3),
        "n_pct": round(100 * ns / bases, 3),
        "mean_phred": round(quality_sum / bases, 3),
        "q20_pct": round(100 * q20 / bases, 3),
        "q30_pct": round(100 * q30 / bases, 3),
        "per_cycle_mean_quality": [
            round(total / count, 3) for total, count in zip(cycle_quality_sum, cycle_base_count)
        ],
    }


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def load_manifest(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        fields = set(reader.fieldnames or [])
        missing = sorted(REQUIRED_COLUMNS - fields)
        if missing:
            raise FastqError(f"manifest missing columns: {', '.join(missing)}")
        rows = [{key: (value or "").strip() for key, value in row.items()} for row in reader]
    if not rows:
        raise FastqError("manifest contains no samples")
    sample_ids = [row["sample_id"] for row in rows]
    if any(not value for value in sample_ids):
        raise FastqError("manifest contains an empty sample_id")
    duplicates = [value for value, count in Counter(sample_ids).items() if count > 1]
    if duplicates:
        raise FastqError(f"duplicate sample_id values: {', '.join(sorted(duplicates))}")
    for row in rows:
        for field in REQUIRED_COLUMNS:
            if not row[field]:
                raise FastqError(f"sample {row['sample_id']}: empty required field {field}")
    return rows


def resolve_input(manifest: Path, value: str) -> Path:
    candidate = Path(value).expanduser()
    if not candidate.is_absolute():
        candidate = manifest.parent / candidate
    if not candidate.is_file():
        raise FastqError(f"input FASTQ not found: {value}")
    return candidate.resolve()


def write_tsv(path: Path, rows: list[dict[str, object]]) -> None:
    fields = [
        "sample_id",
        "participant_id",
        "group",
        "batch",
        "mate",
        "fastq",
        "reads",
        "bases",
        "mean_read_length",
        "min_read_length",
        "max_read_length",
        "gc_pct",
        "n_pct",
        "mean_phred",
        "q20_pct",
        "q30_pct",
    ]
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, delimiter="\t", extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def line_svg(rows: list[dict[str, object]]) -> str:
    width, height = 920, 520
    left, right, top, bottom = 75, 25, 45, 75
    plot_w, plot_h = width - left - right, height - top - bottom
    max_cycle = max(len(row["per_cycle_mean_quality"]) for row in rows)  # type: ignore[arg-type]
    max_q = max(45.0, max(max(row["per_cycle_mean_quality"]) for row in rows) + 2)  # type: ignore[arg-type]
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
        '<rect width="100%" height="100%" fill="white"/>',
        '<text x="75" y="27" font-family="Arial" font-size="20" font-weight="700" fill="#111827">Per-cycle mean base quality</text>',
    ]
    for threshold in (20, 30, 40):
        y = top + plot_h * (1 - threshold / max_q)
        parts.append(f'<line x1="{left}" y1="{y:.2f}" x2="{left + plot_w}" y2="{y:.2f}" stroke="#E5E7EB"/>')
        parts.append(f'<text x="{left - 12}" y="{y + 4:.2f}" text-anchor="end" font-family="Arial" font-size="12" fill="#4B5563">{threshold}</text>')
    for index, row in enumerate(rows):
        values = row["per_cycle_mean_quality"]
        points = []
        for cycle, value in enumerate(values, 1):  # type: ignore[arg-type]
            x = left + plot_w * (cycle - 1) / max(1, max_cycle - 1)
            y = top + plot_h * (1 - float(value) / max_q)
            points.append(f"{x:.2f},{y:.2f}")
        color = COLORS[index % len(COLORS)]
        parts.append(f'<polyline points="{" ".join(points)}" fill="none" stroke="{color}" stroke-width="2"/>')
    parts.extend([
        f'<line x1="{left}" y1="{top + plot_h}" x2="{left + plot_w}" y2="{top + plot_h}" stroke="#111827"/>',
        f'<line x1="{left}" y1="{top}" x2="{left}" y2="{top + plot_h}" stroke="#111827"/>',
        f'<text x="{left + plot_w / 2}" y="{height - 18}" text-anchor="middle" font-family="Arial" font-size="14">Read cycle</text>',
        f'<text x="18" y="{top + plot_h / 2}" transform="rotate(-90 18 {top + plot_h / 2})" text-anchor="middle" font-family="Arial" font-size="14">Mean Phred score</text>',
    ])
    legend_y = height - 48
    for index, row in enumerate(rows):
        x = left + (index % 4) * 200
        y = legend_y + (index // 4) * 18
        label = html.escape(f"{row['sample_id']} {row['mate']}")
        color = COLORS[index % len(COLORS)]
        parts.append(f'<line x1="{x}" y1="{y}" x2="{x + 20}" y2="{y}" stroke="{color}" stroke-width="3"/>')
        parts.append(f'<text x="{x + 27}" y="{y + 4}" font-family="Arial" font-size="11">{label}</text>')
    parts.append("</svg>")
    return "\n".join(parts) + "\n"


def bar_svg(rows: list[dict[str, object]]) -> str:
    sample_reads: dict[str, int] = {}
    for row in rows:
        sample_reads[str(row["sample_id"])] = sample_reads.get(str(row["sample_id"]), 0) + int(row["reads"])
    width = max(720, 130 + 95 * len(sample_reads))
    height, left, right, top, bottom = 500, 75, 25, 55, 95
    plot_w, plot_h = width - left - right, height - top - bottom
    maximum = max(sample_reads.values())
    bar_w = min(60, plot_w / max(1, len(sample_reads)) * 0.65)
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
        '<rect width="100%" height="100%" fill="white"/>',
        '<text x="75" y="30" font-family="Arial" font-size="20" font-weight="700" fill="#111827">Paired FASTQ read count</text>',
        f'<line x1="{left}" y1="{top + plot_h}" x2="{left + plot_w}" y2="{top + plot_h}" stroke="#111827"/>',
    ]
    slot = plot_w / len(sample_reads)
    for index, (sample, value) in enumerate(sample_reads.items()):
        x = left + slot * index + (slot - bar_w) / 2
        bar_h = plot_h * value / maximum
        y = top + plot_h - bar_h
        parts.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{bar_w:.2f}" height="{bar_h:.2f}" rx="3" fill="#2357A6"/>')
        parts.append(f'<text x="{x + bar_w / 2:.2f}" y="{y - 7:.2f}" text-anchor="middle" font-family="Arial" font-size="12">{value:,}</text>')
        parts.append(f'<text x="{x + bar_w / 2:.2f}" y="{top + plot_h + 20}" text-anchor="middle" font-family="Arial" font-size="12">{html.escape(sample)}</text>')
    parts.append(f'<text x="18" y="{top + plot_h / 2}" transform="rotate(-90 18 {top + plot_h / 2})" text-anchor="middle" font-family="Arial" font-size="14">Reads across R1 and R2</text>')
    parts.append("</svg>")
    return "\n".join(parts) + "\n"


def paired_fastq_status(read1: Path, read2: Path, max_reads: int | None) -> tuple[bool, str]:
    """Verify mate count and read-name concordance for a bounded FASTQ scan."""
    inspected = 0
    with open_text(read1) as first, open_text(read2) as second:
        first_records = records(first, read1.name)
        second_records = records(second, read2.name)
        while max_reads is None or inspected < max_reads:
            left = next(first_records, None)
            right = next(second_records, None)
            if left is None and right is None:
                return True, f"{inspected:,} paired records matched"
            if left is None or right is None:
                return False, f"mate record-count mismatch after {inspected:,} pairs"
            left_name = left[0].split()[0].removesuffix("/1")
            right_name = right[0].split()[0].removesuffix("/2")
            if left_name != right_name:
                return False, f"read-name mismatch at pair {inspected + 1:,}"
            inspected += 1
    return True, f"{inspected:,} paired records matched (bounded scan)"


def markdown_report(
    rows: list[dict[str, object]],
    pair_status: dict[str, tuple[bool, str]],
    q30_threshold: float,
) -> str:
    total_reads = sum(int(row["reads"]) for row in rows)
    total_bases = sum(int(row["bases"]) for row in rows)
    q30 = sum(float(row["q30_pct"]) * int(row["bases"]) for row in rows) / total_bases
    mean_q = sum(float(row["mean_phred"]) * int(row["bases"]) for row in rows) / total_bases
    samples = sorted(pair_status)
    pair_gate = "PASS" if all(status for status, _ in pair_status.values()) else "REVIEW"
    q30_gate = "PASS" if q30 >= q30_threshold else "REVIEW"
    lines = [
        "# FASTQ QC report",
        "",
        f"**Route:** `{ROUTE_ID}` v{ROUTE_VERSION}  ",
        f"**Samples:** {len(samples)}  ",
        f"**Reads inspected:** {total_reads:,}  ",
        f"**Bases inspected:** {total_bases:,}",
        "",
        "## Route gates",
        "",
        "| Gate | Status | Observed |",
        "|---|---|---|",
        f"| Paired FASTQ names and record counts agree | {pair_gate} | {sum(status for status, _ in pair_status.values())}/{len(pair_status)} samples |",
        f"| Aggregate Q30 ≥ {q30_threshold:g}% | {q30_gate} | {q30:.2f}% |",
        f"| Mean base quality | INFO | {mean_q:.2f} |",
        "",
        "## Sample metrics",
        "",
        "| Sample | Mate | Reads | Mean length | GC% | Q30% |",
        "|---|---:|---:|---:|---:|---:|",
    ]
    for row in rows:
        lines.append(
            f"| {row['sample_id']} | {row['mate']} | {int(row['reads']):,} | "
            f"{float(row['mean_read_length']):.1f} | {float(row['gc_pct']):.2f} | {float(row['q30_pct']):.2f} |"
        )
    lines.extend([
        "",
        "## Files",
        "",
        "- Machine-readable metrics: `qc/fastq_qc.tsv`, `qc/fastq_qc.json`",
        "- Figures: `figures/per-cycle-mean-quality.svg`, `figures/read-summary.svg`",
        "- Manuscript text: `manuscript/Methods.md`, `manuscript/Results.md`",
        "- Provenance: `provenance/run-manifest.json`",
        "",
    ])
    return "\n".join(lines)


def manuscript_text(
    rows: list[dict[str, object]],
    manifest_rows: list[dict[str, str]],
    max_reads: int | None,
    route_id: str,
    route_version: str,
) -> tuple[str, str]:
    groups = Counter(row["group"] for row in manifest_rows)
    total_reads = sum(int(row["reads"]) for row in rows)
    total_bases = sum(int(row["bases"]) for row in rows)
    weighted_q30 = sum(float(row["q30_pct"]) * int(row["bases"]) for row in rows) / total_bases
    mean_lengths = [float(row["mean_read_length"]) for row in rows]
    gc_values = [float(row["gc_pct"]) for row in rows]
    group_text = ", ".join(f"{name} (n={count})" for name, count in sorted(groups.items()))
    scope = f"the first {max_reads:,} records per mate" if max_reads is not None else "all records"
    methods = (
        "# Methods — raw FASTQ quality control\n\n"
        f"Paired-end FASTQ files from {len(manifest_rows)} samples ({group_text}) were evaluated with "
        f"cfDNA Skills Route Pack `{route_id}` v{route_version}. The workflow parsed {scope}, verified "
        "FASTQ record structure and mate-level record-count concordance, and calculated read count, base count, "
        "read-length distribution, GC and ambiguous-base fractions, mean Phred+33 quality, Q20, Q30, and "
        "per-cycle mean quality. Input files were linked to participant, group, and batch identifiers through a "
        "versioned sample manifest. SHA-256 checksums and executed parameters were retained in the run provenance.\n"
    )
    results = (
        "# Results — raw FASTQ quality control\n\n"
        f"Quality control evaluated {total_reads:,} reads and {total_bases:,} bases across {len(manifest_rows)} paired-end samples. "
        f"The aggregate Q30 fraction was {weighted_q30:.2f}%. Mate-level mean read lengths ranged from "
        f"{min(mean_lengths):.1f} to {max(mean_lengths):.1f} bases, and GC content ranged from "
        f"{min(gc_values):.2f}% to {max(gc_values):.2f}%. Detailed sample-level metrics and per-cycle quality "
        "profiles are provided in the QC tables and vector figures generated with the run.\n"
    )
    return methods, results


def run(
    manifest: Path,
    outdir: Path,
    max_reads: int | None,
    q30_threshold: float,
    route_id: str,
    route_version: str,
) -> None:
    manifest_rows = load_manifest(manifest)
    metric_rows: list[dict[str, object]] = []
    inputs: list[dict[str, str]] = [{"path": manifest.name, "sha256": sha256(manifest)}]
    pair_status: dict[str, tuple[bool, str]] = {}
    seen_inputs: set[Path] = set()
    for sample in manifest_rows:
        sample_metrics: dict[str, dict[str, object]] = {}
        for mate, field in (("R1", "fastq_r1"), ("R2", "fastq_r2")):
            input_path = resolve_input(manifest, sample[field])
            metrics = inspect_fastq(input_path, max_reads)
            sample_metrics[mate] = metrics
            metric_rows.append({
                "sample_id": sample["sample_id"],
                "participant_id": sample["participant_id"],
                "group": sample["group"],
                "batch": sample["batch"],
                "mate": mate,
                "fastq": sample[field],
                **metrics,
            })
            if input_path not in seen_inputs:
                inputs.append({"path": sample[field], "sha256": sha256(input_path)})
                seen_inputs.add(input_path)
        pair_status[sample["sample_id"]] = paired_fastq_status(
            resolve_input(manifest, sample["fastq_r1"]),
            resolve_input(manifest, sample["fastq_r2"]),
            max_reads,
        )

    directories = {name: outdir / name for name in ("qc", "figures", "reports", "manuscript", "provenance")}
    for directory in directories.values():
        directory.mkdir(parents=True, exist_ok=True)
    write_tsv(directories["qc"] / "fastq_qc.tsv", metric_rows)
    (directories["qc"] / "fastq_qc.json").write_text(
        json.dumps({"route": route_id, "version": route_version, "samples": metric_rows}, indent=2) + "\n",
        encoding="utf-8",
    )
    (directories["figures"] / "per-cycle-mean-quality.svg").write_text(line_svg(metric_rows), encoding="utf-8")
    (directories["figures"] / "read-summary.svg").write_text(bar_svg(metric_rows), encoding="utf-8")
    (directories["reports"] / "QC-report.md").write_text(
        markdown_report(metric_rows, pair_status, q30_threshold), encoding="utf-8"
    )
    methods, results = manuscript_text(metric_rows, manifest_rows, max_reads, route_id, route_version)
    (directories["manuscript"] / "Methods.md").write_text(methods, encoding="utf-8")
    (directories["manuscript"] / "Results.md").write_text(results, encoding="utf-8")
    provenance = {
        "route": route_id,
        "route_version": route_version,
        "stage": "raw-qc",
        "parameters": {
            "max_reads_per_mate": max_reads,
            "q30_threshold": q30_threshold,
            "pairing_check": "read name plus record count",
        },
        "inputs": inputs,
        "outputs": [
            "qc/fastq_qc.tsv",
            "qc/fastq_qc.json",
            "figures/per-cycle-mean-quality.svg",
            "figures/read-summary.svg",
            "reports/QC-report.md",
            "manuscript/Methods.md",
            "manuscript/Results.md",
        ],
    }
    (directories["provenance"] / "run-manifest.json").write_text(
        json.dumps(provenance, indent=2) + "\n", encoding="utf-8"
    )
    failures = [sample for sample, (passed, _) in pair_status.items() if not passed]
    if failures:
        raise FastqError(f"paired FASTQ validation failed for: {', '.join(sorted(failures))}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", required=True, type=Path)
    parser.add_argument("--outdir", required=True, type=Path)
    parser.add_argument("--max-reads", type=int, default=None)
    parser.add_argument("--q30-threshold", type=float, default=75.0)
    parser.add_argument("--route-id", default=ROUTE_ID)
    parser.add_argument("--route-version", default=ROUTE_VERSION)
    arguments = parser.parse_args()
    if arguments.max_reads is not None and arguments.max_reads < 1:
        parser.error("--max-reads must be positive")
    if not 0 <= arguments.q30_threshold <= 100:
        parser.error("--q30-threshold must be between 0 and 100")
    try:
        run(
            arguments.manifest.resolve(),
            arguments.outdir.resolve(),
            arguments.max_reads,
            arguments.q30_threshold,
            arguments.route_id,
            arguments.route_version,
        )
    except (OSError, FastqError, UnicodeError) as exc:
        print(f"FASTQ QC failed: {exc}", file=sys.stderr)
        return 2
    print(f"FASTQ QC complete: {arguments.outdir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
