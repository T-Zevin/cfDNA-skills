#!/usr/bin/env python3
"""Validate repository structure, metadata, Atlas data, examples, and evals."""

from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILLS = (
    "cfdna-discovery",
    "cfdna-replay",
    "cfdna-cancer-screening",
    "cfdna-cancer-profiling",
    "cfdna-cancer-monitoring",
    "cfdna-transplant",
    "cfdna-prenatal",
    "cfdna-tissue-origin",
)
FORBIDDEN = ("TODO", "TBD", "YOUR_NAME", "example.com/repository")


def frontmatter(path: Path) -> dict[str, str]:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        raise ValueError(f"{path}: missing YAML frontmatter")
    parts = text.split("---\n", 2)
    if len(parts) < 3:
        raise ValueError(f"{path}: unterminated YAML frontmatter")
    result: dict[str, str] = {}
    for line in parts[1].splitlines():
        if ":" in line:
            key, value = line.split(":", 1)
            result[key.strip()] = value.strip().strip('"\'')
    return result


def validate_skills(errors: list[str]) -> None:
    for skill in SKILLS:
        directory = ROOT / "skills" / skill
        skill_file = directory / "SKILL.md"
        agents_file = directory / "agents" / "openai.yaml"
        if not skill_file.is_file():
            errors.append(f"missing {skill_file}")
            continue
        try:
            metadata = frontmatter(skill_file)
        except (OSError, ValueError) as exc:
            errors.append(str(exc))
            continue
        if set(metadata) != {"name", "description"}:
            errors.append(f"{skill_file}: frontmatter must contain only name and description")
        if metadata.get("name") != skill:
            errors.append(f"{skill_file}: name must match directory")
        description = metadata.get("description", "")
        if not 40 <= len(description) <= 1024:
            errors.append(f"{skill_file}: description length must be 40–1024 characters")
        if not agents_file.is_file():
            errors.append(f"missing {agents_file}")
        else:
            agents = agents_file.read_text(encoding="utf-8")
            if f"${skill}" not in agents:
                errors.append(f"{agents_file}: default prompt must mention ${skill}")
        for shared in ("evidence-policy.md", "terminology.md"):
            if str(Path("../_shared/core") / shared) not in skill_file.read_text(encoding="utf-8"):
                errors.append(f"{skill_file}: must route to shared {shared}")


def validate_json_files(errors: list[str]) -> None:
    for path in sorted(ROOT.rglob("*.json")):
        try:
            json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            errors.append(f"{path}: {exc}")
    for path in sorted(ROOT.rglob("*.jsonl")):
        try:
            for line_number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
                if line.strip():
                    json.loads(line)
        except (OSError, json.JSONDecodeError) as exc:
            errors.append(f"{path}:{line_number}: {exc}")


def validate_placeholders(errors: list[str]) -> None:
    for path in sorted(ROOT.rglob("*")):
        if not path.is_file() or ".git" in path.parts or path.suffix.casefold() in {".png", ".jpg", ".jpeg", ".gif", ".pdf"}:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for token in FORBIDDEN:
            if token in text and path != Path(__file__):
                errors.append(f"{path}: contains placeholder token {token!r}")


def validate_links(errors: list[str]) -> None:
    pattern = re.compile(r"\[[^]]+\]\((?!https?://|#)([^)]+)\)")
    for path in sorted(ROOT.rglob("*.md")):
        for target in pattern.findall(path.read_text(encoding="utf-8")):
            target_path = target.split("#", 1)[0]
            if target_path and not (path.parent / target_path).resolve().exists():
                errors.append(f"{path}: broken local link {target!r}")


def main() -> int:
    errors: list[str] = []
    validate_skills(errors)
    validate_json_files(errors)
    validate_placeholders(errors)
    validate_links(errors)
    atlas = subprocess.run(
        [sys.executable, str(ROOT / "skills" / "_shared" / "scripts" / "validate_atlas.py")],
        capture_output=True,
        text=True,
        check=False,
    )
    if atlas.returncode:
        errors.append(atlas.stderr.strip() or atlas.stdout.strip())
    routes = subprocess.run(
        [sys.executable, str(ROOT / "skills" / "_shared" / "scripts" / "validate_routes.py")],
        capture_output=True,
        text=True,
        check=False,
    )
    if routes.returncode:
        errors.append(routes.stderr.strip() or routes.stdout.strip())
    benchmarks = subprocess.run(
        [sys.executable, str(ROOT / "skills" / "_shared" / "scripts" / "validate_benchmarks.py")],
        capture_output=True,
        text=True,
        check=False,
    )
    if benchmarks.returncode:
        errors.append(benchmarks.stderr.strip() or benchmarks.stdout.strip())
    literature_outputs = subprocess.run(
        [sys.executable, str(ROOT / "scripts" / "build_literature_outputs.py"), "--check"],
        capture_output=True,
        text=True,
        check=False,
    )
    if literature_outputs.returncode:
        errors.append(literature_outputs.stderr.strip() or literature_outputs.stdout.strip())
    if errors:
        print("Repository validation failed:", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1
    print(f"Repository valid: {len(SKILLS)} skills, 19 routes, Route Packs, cfDNA Bench, Evidence Atlas, and literature exports checked.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
