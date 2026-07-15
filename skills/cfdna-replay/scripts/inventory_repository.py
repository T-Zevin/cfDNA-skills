#!/usr/bin/env python3
"""Create a deterministic artifact inventory for a local reproduction target."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


IGNORED_DIRS = {".git", ".hg", ".svn", ".tox", ".venv", "venv", "node_modules", "__pycache__"}
LOCK_NAMES = {
    "environment.yml", "environment.yaml", "requirements.txt", "requirements.lock",
    "poetry.lock", "pdm.lock", "uv.lock", "renv.lock", "package-lock.json", "yarn.lock",
    "dockerfile", "singularity", "singularity.def", "apptainer.def",
}
LICENSE_PREFIXES = ("license", "copying", "notice")
CODE_EXTENSIONS = {".py", ".r", ".rmd", ".ipynb", ".sh", ".bash", ".nf", ".smk", ".jl", ".m", ".cpp", ".c", ".java"}
CONFIG_EXTENSIONS = {".json", ".yaml", ".yml", ".toml", ".ini", ".cfg", ".conf", ".xml"}
DATA_EXTENSIONS = {".csv", ".tsv", ".bed", ".bedgraph", ".vcf", ".bam", ".cram", ".fastq", ".fq", ".gz", ".parquet", ".h5", ".hdf5"}


def classify(path: Path) -> str:
    name = path.name.casefold()
    suffix = path.suffix.casefold()
    if name in LOCK_NAMES or name.startswith("dockerfile"):
        return "environment"
    if name.startswith(LICENSE_PREFIXES):
        return "license"
    if suffix in CODE_EXTENSIONS:
        return "code"
    if suffix in CONFIG_EXTENSIONS:
        return "configuration"
    if suffix in DATA_EXTENSIONS:
        return "data_or_binary"
    if name.startswith("readme") or suffix in {".md", ".rst", ".txt"}:
        return "documentation"
    return "other"


def sha256(path: Path, maximum_bytes: int) -> str | None:
    if path.stat().st_size > maximum_bytes:
        return None
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def inventory(root: Path, maximum_bytes: int) -> dict[str, Any]:
    artifacts = []
    category_counts: dict[str, int] = {}
    for current, dirs, files in os.walk(root):
        dirs[:] = sorted(directory for directory in dirs if directory not in IGNORED_DIRS)
        for filename in sorted(files):
            path = Path(current) / filename
            try:
                relative = path.relative_to(root).as_posix()
                size = path.stat().st_size
                category = classify(path)
                checksum = sha256(path, maximum_bytes)
            except OSError as exc:
                artifacts.append({"path": str(path), "category": "unreadable", "error": str(exc)})
                category_counts["unreadable"] = category_counts.get("unreadable", 0) + 1
                continue
            artifacts.append(
                {
                    "path": relative,
                    "category": category,
                    "bytes": size,
                    "sha256": checksum,
                    "hash_status": "computed" if checksum else "skipped_size_limit",
                }
            )
            category_counts[category] = category_counts.get(category, 0) + 1

    environment_files = [item["path"] for item in artifacts if item.get("category") == "environment"]
    license_files = [item["path"] for item in artifacts if item.get("category") == "license"]
    warnings = []
    if not environment_files:
        warnings.append("No environment or lock file detected; dependency versions may be under-specified.")
    if not license_files:
        warnings.append("No license file detected; redistribution and reuse terms require review.")
    if not any(item.get("category") == "code" for item in artifacts):
        warnings.append("No recognized analysis code detected.")

    return {
        "artifact_type": "repository_inventory",
        "schema_version": "1.0",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "root": str(root.resolve()),
        "summary": {
            "file_count": len(artifacts),
            "category_counts": category_counts,
            "environment_files": environment_files,
            "license_files": license_files,
            "warnings": warnings,
        },
        "artifacts": artifacts,
    }


def markdown(report: dict[str, Any]) -> str:
    summary = report["summary"]
    lines = [
        "# Repository artifact inventory",
        "",
        f"- Root: `{report['root']}`",
        f"- Files: **{summary['file_count']}**",
        f"- Generated: `{report['generated_at']}`",
        "",
        "## Reproduction warnings",
        "",
    ]
    if summary["warnings"]:
        lines.extend(f"- {warning}" for warning in summary["warnings"])
    else:
        lines.append("- No structural warnings detected.")
    lines.extend(["", "## Artifacts", "", "| Path | Category | Bytes | SHA-256 |", "|---|---:|---:|---|"])
    for item in report["artifacts"]:
        digest = item.get("sha256") or item.get("error") or "not computed"
        lines.append(f"| `{item['path']}` | {item.get('category', '')} | {item.get('bytes', '')} | `{digest}` |")
    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repository", type=Path)
    parser.add_argument("--format", choices=("json", "markdown"), default="json")
    parser.add_argument("--output", type=Path)
    parser.add_argument("--max-hash-mb", type=float, default=20.0)
    args = parser.parse_args()
    if not args.repository.is_dir():
        print(f"error: not a directory: {args.repository}", file=sys.stderr)
        return 2
    if args.max_hash_mb <= 0:
        print("error: --max-hash-mb must be positive", file=sys.stderr)
        return 2
    report = inventory(args.repository, int(args.max_hash_mb * 1024 * 1024))
    output = json.dumps(report, ensure_ascii=False, indent=2) + "\n" if args.format == "json" else markdown(report)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(output, encoding="utf-8")
        print(f"Wrote {args.output}")
    else:
        print(output, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
