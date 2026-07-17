#!/usr/bin/env python3
"""Validate the canonical cfDNA route catalog."""

from __future__ import annotations

import json
import sys
from pathlib import Path


SHARED = Path(__file__).resolve().parents[1]
ROOT = SHARED.parents[1]
CATALOG = SHARED / "routes" / "catalog.json"
RUNTIME_MAP = SHARED / "routes" / "runtime-map.json"
DOMAIN_SKILLS = {
    "cfdna-cancer-screening",
    "cfdna-cancer-profiling",
    "cfdna-cancer-monitoring",
    "cfdna-transplant",
    "cfdna-prenatal",
    "cfdna-tissue-origin",
}
REQUIRED = {
    "id",
    "skill",
    "name",
    "applications",
    "assay",
    "signals",
    "prior_information",
    "literature_query",
}
MATURITY = {"specified", "protocol-locked", "executable-smoke", "validated-reference"}
ENTRY_STATES = {"idea", "specimens", "fastq", "bam-cram", "feature-table", "public-data", "paper-replay"}


def validate_runtime_map(route_ids: set[str], errors: list[str]) -> None:
    try:
        runtime = json.loads(RUNTIME_MAP.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        errors.append(f"runtime map error: {exc}")
        return
    archetypes = runtime.get("archetypes")
    routes = runtime.get("routes")
    if not isinstance(archetypes, list) or not isinstance(routes, list):
        errors.append("runtime map must contain archetypes and routes lists")
        return
    archetype_ids = [item.get("id") for item in archetypes if isinstance(item, dict)]
    if len(archetype_ids) != len(set(archetype_ids)) or len(archetype_ids) != 8:
        errors.append("runtime map must contain 8 unique archetypes")
    mapped_ids = {item.get("route_id") for item in routes if isinstance(item, dict)}
    if mapped_ids != route_ids:
        errors.append(f"runtime route coverage differs: missing={sorted(route_ids - mapped_ids)}, extra={sorted(mapped_ids - route_ids)}")
    for number, item in enumerate(routes, 1):
        if not isinstance(item, dict):
            errors.append(f"runtime route {number}: must be an object")
            continue
        identifier = item.get("route_id")
        if item.get("archetype") not in archetype_ids:
            errors.append(f"{identifier}: unknown runtime archetype {item.get('archetype')!r}")
        if item.get("maturity") not in MATURITY:
            errors.append(f"{identifier}: invalid runtime maturity {item.get('maturity')!r}")
        pack_path = item.get("pack_path")
        if not pack_path:
            continue
        pack = SHARED / "routes" / str(pack_path)
        route_file = pack / "route.json"
        if not route_file.is_file():
            errors.append(f"{identifier}: missing Route Pack route.json")
            continue
        try:
            route = json.loads(route_file.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"{route_file}: {exc}")
            continue
        for field in ("id", "version", "domain_skill", "name", "maturity", "entry_states", "layers", "outputs", "evidence"):
            if field not in route:
                errors.append(f"{identifier}: route.json missing {field}")
        if route.get("id") != identifier:
            errors.append(f"{identifier}: route.json id mismatch")
        if route.get("domain_skill") not in DOMAIN_SKILLS:
            errors.append(f"{identifier}: route.json has unknown domain skill")
        maturity = route.get("maturity", {})
        if not isinstance(maturity, dict) or any(maturity.get(layer) not in MATURITY for layer in ("design", "lab", "workflow")):
            errors.append(f"{identifier}: invalid layer maturity")
        entries = route.get("entry_states")
        if not isinstance(entries, list) or not entries or not set(entries).issubset(ENTRY_STATES):
            errors.append(f"{identifier}: invalid entry_states")
        layers = route.get("layers", {})
        if not isinstance(layers, dict):
            errors.append(f"{identifier}: layers must be an object")
            continue
        for layer in ("design", "lab", "workflow"):
            files = layers.get(layer, {}).get("files") if isinstance(layers.get(layer), dict) else None
            if not isinstance(files, list) or not files:
                errors.append(f"{identifier}: {layer} must list files")
                continue
            for relative in files:
                if not isinstance(relative, str) or not (pack / relative).is_file():
                    errors.append(f"{identifier}: missing listed file {relative!r}")
        if not (pack / "reporting" / "output-contract.md").is_file():
            errors.append(f"{identifier}: missing reporting/output-contract.md")
        if item.get("maturity") in {"executable-smoke", "validated-reference"}:
            for relative in ("test/manifest.csv", "test/expected.json"):
                if not (pack / relative).is_file():
                    errors.append(f"{identifier}: executable pack missing {relative}")


def main() -> int:
    errors: list[str] = []
    try:
        records = json.loads(CATALOG.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"Route catalog error: {exc}", file=sys.stderr)
        return 1
    if not isinstance(records, list):
        print("Route catalog root must be a list", file=sys.stderr)
        return 1

    identifiers: set[str] = set()
    coverage = {skill: 0 for skill in DOMAIN_SKILLS}
    for number, record in enumerate(records, 1):
        if not isinstance(record, dict):
            errors.append(f"record {number}: must be an object")
            continue
        missing = sorted(REQUIRED - record.keys())
        if missing:
            errors.append(f"record {number}: missing {', '.join(missing)}")
        identifier = record.get("id")
        if not isinstance(identifier, str) or not identifier:
            errors.append(f"record {number}: id must be a non-empty string")
        elif identifier in identifiers:
            errors.append(f"duplicate route id: {identifier}")
        else:
            identifiers.add(identifier)
        skill = record.get("skill")
        if skill not in DOMAIN_SKILLS:
            errors.append(f"{identifier or number}: unknown domain skill {skill!r}")
        else:
            coverage[skill] += 1
            if not (ROOT / "skills" / skill / "SKILL.md").is_file():
                errors.append(f"{identifier}: missing skill directory {skill}")
        for field in ("applications", "signals"):
            value = record.get(field)
            if not isinstance(value, list) or not value or not all(isinstance(item, str) and item for item in value):
                errors.append(f"{identifier or number}: {field} must be a non-empty string list")
        for field in ("name", "assay", "prior_information", "literature_query"):
            if not isinstance(record.get(field), str) or not record[field].strip():
                errors.append(f"{identifier or number}: {field} must be a non-empty string")

    for skill, count in sorted(coverage.items()):
        if count == 0:
            errors.append(f"no routes registered for {skill}")
    if len(records) != 19:
        errors.append(f"expected 19 canonical routes, found {len(records)}")
    validate_runtime_map(identifiers, errors)

    if errors:
        print("Route validation failed:", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1
    print(f"Route catalog valid: {len(records)} routes, 8 workflow archetypes, and versioned Route Packs checked.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
