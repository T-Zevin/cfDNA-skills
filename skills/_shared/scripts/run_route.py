#!/usr/bin/env python3
"""List, inspect, preflight, and execute versioned cfDNA Route Packs."""

from __future__ import annotations

import argparse
import csv
import json
import shutil
import subprocess
import sys
from pathlib import Path


SHARED = Path(__file__).resolve().parents[1]
ROUTES_DIR = SHARED / "routes"
RUNTIME_MAP = ROUTES_DIR / "runtime-map.json"
RAW_REQUIRED = {"sample_id", "participant_id", "group", "batch", "fastq_r1", "fastq_r2"}


def load_runtime() -> dict[str, object]:
    return json.loads(RUNTIME_MAP.read_text(encoding="utf-8"))


def find_route(identifier: str) -> tuple[dict[str, object], Path | None]:
    runtime = load_runtime()
    for route in runtime["routes"]:  # type: ignore[index]
        if route["route_id"] == identifier:
            pack = ROUTES_DIR / str(route["pack_path"]) if route.get("pack_path") else None
            return route, pack
    raise ValueError(f"unknown route: {identifier}")


def load_route_pack(pack: Path) -> dict[str, object]:
    return json.loads((pack / "route.json").read_text(encoding="utf-8"))


def manifest_issues(path: Path) -> list[str]:
    issues: list[str] = []
    if not path.is_file():
        return [f"manifest not found: {path}"]
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        missing = sorted(RAW_REQUIRED - set(reader.fieldnames or []))
        if missing:
            return [f"manifest missing columns: {', '.join(missing)}"]
        rows = list(reader)
    if not rows:
        return ["manifest contains no samples"]
    sample_ids: set[str] = set()
    for number, row in enumerate(rows, 2):
        sample_id = (row.get("sample_id") or "").strip()
        if not sample_id:
            issues.append(f"row {number}: empty sample_id")
        elif sample_id in sample_ids:
            issues.append(f"row {number}: duplicate sample_id {sample_id}")
        sample_ids.add(sample_id)
        for field in RAW_REQUIRED:
            if not (row.get(field) or "").strip():
                issues.append(f"row {number}: empty {field}")
        for field in ("fastq_r1", "fastq_r2"):
            value = (row.get(field) or "").strip()
            if value:
                candidate = Path(value).expanduser()
                if not candidate.is_absolute():
                    candidate = path.parent / candidate
                if not candidate.is_file():
                    issues.append(f"row {number}: {field} not found: {value}")
    return issues


def preflight(arguments: argparse.Namespace, pack: Path) -> dict[str, object]:
    checks: list[dict[str, object]] = []

    def add(name: str, passed: bool, detail: str) -> None:
        checks.append({"check": name, "status": "PASS" if passed else "FAIL", "detail": detail})

    manifest = arguments.manifest.resolve()
    issues = manifest_issues(manifest)
    add("sample manifest", not issues, "; ".join(issues) if issues else f"{manifest.name} is ready")
    workflow = pack / "workflow"
    raw_qc = workflow / "bin" / "fastq_qc.py"
    add("raw-QC implementation", raw_qc.is_file(), str(raw_qc.relative_to(pack)) if raw_qc.is_file() else "missing workflow/bin/fastq_qc.py")
    if arguments.stage != "raw-qc":
        for executable in ("nextflow", "conda"):
            location = shutil.which(executable)
            add(executable, location is not None, location or f"{executable} not found on PATH")
        bundle = arguments.reference_bundle.resolve() if arguments.reference_bundle else None
        add("reference bundle", bool(bundle and bundle.is_dir()), str(bundle) if bundle and bundle.is_dir() else "supply --reference-bundle")
        if bundle and bundle.is_dir():
            required = {
                "reference FASTA": arguments.reference_fasta,
                "reference 2bit": arguments.reference_2bit,
                "chromosome sizes": arguments.chrom_sizes,
                "DELFI bins": arguments.delfi_bins,
            }
            for name, relative in required.items():
                candidate = bundle / relative
                add(name, candidate.is_file(), relative)
            prefix = bundle / arguments.reference_fasta
            add("FASTA index", (bundle / f"{arguments.reference_fasta}.fai").is_file(), f"{arguments.reference_fasta}.fai")
            indexes = list(bundle.glob(f"{prefix.name}.*"))
            add("BWA-MEM2 index", len(indexes) >= 3, f"{len(indexes)} index-sidecar candidates")
            if arguments.run_wps:
                candidate = bundle / arguments.wps_regions
                add("WPS regions", candidate.is_file(), arguments.wps_regions)
        add("Nextflow definition", (workflow / "main.nf").is_file(), "workflow/main.nf")
        add("pinned environment", (workflow / "environment.yml").is_file(), "workflow/environment.yml")
    return {
        "route": arguments.route,
        "stage": arguments.stage,
        "ready": all(check["status"] == "PASS" for check in checks),
        "checks": checks,
    }


def print_preflight(report: dict[str, object], as_json: bool) -> None:
    if as_json:
        print(json.dumps(report, indent=2))
        return
    print(f"Route preflight: {report['route']} [{report['stage']}]")
    for check in report["checks"]:  # type: ignore[index]
        print(f"{check['status']:4}  {check['check']}: {check['detail']}")
    print("READY" if report["ready"] else "NOT READY")


def command_list(as_json: bool) -> int:
    runtime = load_runtime()
    routes = runtime["routes"]  # type: ignore[index]
    if as_json:
        print(json.dumps(routes, indent=2))
    else:
        print("ROUTE ID\tARCHETYPE\tMATURITY")
        for route in routes:
            print(f"{route['route_id']}\t{route['archetype']}\t{route['maturity']}")
    return 0


def command_describe(identifier: str) -> int:
    runtime_record, pack = find_route(identifier)
    result: dict[str, object] = {"runtime": runtime_record}
    if pack:
        result["route_pack"] = json.loads((pack / "route.json").read_text(encoding="utf-8"))
        result["path"] = str(pack.relative_to(SHARED.parents[1]))
    print(json.dumps(result, indent=2))
    return 0


def command_preflight(arguments: argparse.Namespace) -> int:
    _, pack = find_route(arguments.route)
    if pack is None:
        raise ValueError(f"route {arguments.route} has no executable pack yet")
    report = preflight(arguments, pack)
    print_preflight(report, arguments.json)
    return 0 if report["ready"] else 2


def command_run(arguments: argparse.Namespace) -> int:
    _, pack = find_route(arguments.route)
    if pack is None:
        raise ValueError(f"route {arguments.route} has no executable pack yet")
    report = preflight(arguments, pack)
    if not report["ready"]:
        print_preflight(report, arguments.json)
        return 2
    workflow = pack / "workflow"
    route_pack = load_route_pack(pack)
    raw_command = [
        sys.executable,
        str(workflow / "bin" / "fastq_qc.py"),
        "--manifest",
        str(arguments.manifest.resolve()),
        "--outdir",
        str(arguments.outdir.resolve()),
        "--q30-threshold",
        str(arguments.q30_threshold),
        "--route-id",
        str(route_pack["id"]),
        "--route-version",
        str(route_pack["version"]),
    ]
    if arguments.max_reads is not None:
        raw_command.extend(["--max-reads", str(arguments.max_reads)])
    if arguments.stage == "raw-qc":
        completed = subprocess.run(raw_command, check=False)
        return completed.returncode
    else:
        raw_completed = subprocess.run(raw_command, check=False)
        if raw_completed.returncode:
            return raw_completed.returncode
        command = [
            "nextflow",
            "run",
            str(workflow / "main.nf"),
            "-c",
            str(workflow / "nextflow.config"),
            "--manifest",
            str(arguments.manifest.resolve()),
            "--reference_bundle",
            str(arguments.reference_bundle.resolve()),
            "--reference_fasta",
            arguments.reference_fasta,
            "--reference_2bit",
            arguments.reference_2bit,
            "--chrom_sizes",
            arguments.chrom_sizes,
            "--delfi_bins",
            arguments.delfi_bins,
            "--outdir",
            str(arguments.outdir.resolve()),
            "-resume",
        ]
        if arguments.run_wps:
            command.extend(["--run_wps", "true", "--wps_regions", arguments.wps_regions])
    completed = subprocess.run(command, check=False)
    return completed.returncode


def execution_arguments(parser: argparse.ArgumentParser) -> None:
    parser.add_argument("route")
    parser.add_argument("--stage", choices=("raw-qc", "full"), default="raw-qc")
    parser.add_argument("--manifest", required=True, type=Path)
    parser.add_argument("--reference-bundle", type=Path)
    parser.add_argument("--reference-fasta", default="GRCh38.fa")
    parser.add_argument("--reference-2bit", default="GRCh38.2bit")
    parser.add_argument("--chrom-sizes", default="autosomes.chrom.sizes")
    parser.add_argument("--delfi-bins", default="delfi.100kb.bed")
    parser.add_argument("--run-wps", action="store_true")
    parser.add_argument("--wps-regions", default="wps-regions.bed")
    parser.add_argument("--q30-threshold", type=float, default=75.0)
    parser.add_argument("--json", action="store_true")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    subparsers = parser.add_subparsers(dest="command", required=True)
    list_parser = subparsers.add_parser("list", help="list all canonical routes")
    list_parser.add_argument("--json", action="store_true")
    describe_parser = subparsers.add_parser("describe", help="show a Route Pack contract")
    describe_parser.add_argument("route")
    preflight_parser = subparsers.add_parser("preflight", help="check inputs and runtime")
    execution_arguments(preflight_parser)
    run_parser = subparsers.add_parser("run", help="execute a Route Pack stage")
    execution_arguments(run_parser)
    run_parser.add_argument("--outdir", required=True, type=Path)
    run_parser.add_argument("--max-reads", type=int)
    arguments = parser.parse_args()
    try:
        if arguments.command == "list":
            return command_list(arguments.json)
        if arguments.command == "describe":
            return command_describe(arguments.route)
        if arguments.command == "preflight":
            return command_preflight(arguments)
        return command_run(arguments)
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"Route command failed: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
