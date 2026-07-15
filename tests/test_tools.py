from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PYTHON = sys.executable


def run(*parts: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run([PYTHON, *parts], cwd=ROOT, capture_output=True, text=True, check=False)


class AtlasTests(unittest.TestCase):
    def test_atlas_validates(self) -> None:
        result = run("skills/_shared/scripts/validate_atlas.py")
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_method_query(self) -> None:
        result = run(
            "skills/_shared/scripts/query_atlas.py",
            "methods",
            "--text",
            "fragment",
            "--format",
            "json",
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        records = json.loads(result.stdout)
        self.assertTrue(any(record["id"] == "finaletoolkit" for record in records))

    def test_dataset_assay_shortcut(self) -> None:
        result = run(
            "skills/_shared/scripts/query_atlas.py",
            "datasets",
            "--assay",
            "low-pass-wgs",
            "--format",
            "json",
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue(any(record["id"] == "cristiano-2019-delfi" for record in json.loads(result.stdout)))

    def test_literature_query(self) -> None:
        result = run(
            "skills/_shared/scripts/query_atlas.py",
            "literature",
            "--topic",
            "nucleosome",
            "--role",
            "landmark",
            "--format",
            "json",
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        records = json.loads(result.stdout)
        self.assertTrue(any(record["pmid"] == "26771485" for record in records))

    def test_literature_outputs_are_current(self) -> None:
        result = run("scripts/build_literature_outputs.py", "--check")
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_route_catalog_validates(self) -> None:
        result = run("skills/_shared/scripts/validate_routes.py")
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_route_query(self) -> None:
        result = run(
            "skills/_shared/scripts/query_routes.py",
            "--skill",
            "cfdna-cancer-monitoring",
            "--format",
            "json",
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        records = json.loads(result.stdout)
        self.assertEqual(len(records), 3)
        self.assertTrue(any(record["id"] == "monitoring-tumor-informed-mrd" for record in records))


class DiscoveryInspectionTests(unittest.TestCase):
    def test_confounded_manifest_is_rejected(self) -> None:
        result = run(
            "skills/cfdna-discovery/scripts/audit_manifest.py",
            "tests/fixtures/confounded_manifest.csv",
            "--format",
            "json",
        )
        self.assertEqual(result.returncode, 1)
        report = json.loads(result.stdout)
        codes = {item["code"] for item in report["issues"]}
        self.assertIn("perfect_batch_outcome_confounding", codes)
        self.assertIn("participant_split_leakage", codes)

    def test_balanced_manifest_is_ready(self) -> None:
        result = run(
            "skills/cfdna-discovery/scripts/audit_manifest.py",
            "tests/fixtures/ready_manifest.csv",
            "--format",
            "json",
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout)["decision"], "READY")

    def test_saved_header_is_inspected(self) -> None:
        result = run(
            "skills/cfdna-discovery/scripts/inspect_alignment.py",
            "tests/fixtures/example_header.sam",
            "--header-file",
            "--format",
            "json",
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        report = json.loads(result.stdout)
        self.assertEqual(report["header"]["sort_order"], "coordinate")
        self.assertEqual(report["header"]["sample_names"], ["sample01"])


class ReplayTests(unittest.TestCase):
    def test_inventory_detects_environment_and_license(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "analysis.py").write_text("print('ok')\n", encoding="utf-8")
            (root / "requirements.txt").write_text("numpy==2.0.0\n", encoding="utf-8")
            (root / "LICENSE").write_text("test license\n", encoding="utf-8")
            result = run(
                "skills/cfdna-replay/scripts/inventory_repository.py",
                str(root),
                "--format",
                "json",
            )
        self.assertEqual(result.returncode, 0, result.stderr)
        report = json.loads(result.stdout)
        self.assertIn("requirements.txt", report["summary"]["environment_files"])
        self.assertIn("LICENSE", report["summary"]["license_files"])


class RenderingTests(unittest.TestCase):
    def test_render_artifact(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            destination = Path(directory) / "brief.md"
            result = run(
                "skills/_shared/scripts/render_artifact.py",
                "examples/inputs/discovery-hcc.json",
                str(destination),
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            output = destination.read_text(encoding="utf-8")
            self.assertIn("cfDNA Skills", output)
            self.assertIn("DISCOVERY BRIEF", output)
            self.assertIn("50 HCC cases", output)
            self.assertIn("| Route ID | screening-fragmentomics-wgs |", output)

    def test_renderer_requires_markdown_destination(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            destination = Path(directory) / "brief.html"
            result = run(
                "skills/_shared/scripts/render_artifact.py",
                "examples/inputs/discovery-hcc.json",
                str(destination),
            )
            self.assertEqual(result.returncode, 2)
            self.assertIn(".md extension", result.stderr)

    def test_published_examples_are_markdown(self) -> None:
        output_directory = ROOT / "examples" / "outputs"
        pairs = {
            "discovery-hcc.json": "discovery-brief.md",
            "screening-fragmentomics.json": "screening-execution-pack.md",
            "replay-wps.json": "replay-report.md",
        }
        self.assertEqual({path.name for path in output_directory.iterdir()}, set(pairs.values()))
        with tempfile.TemporaryDirectory() as directory:
            for input_name, output_name in pairs.items():
                generated = Path(directory) / output_name
                result = run(
                    "skills/_shared/scripts/render_artifact.py",
                    f"examples/inputs/{input_name}",
                    str(generated),
                )
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(
                    generated.read_text(encoding="utf-8"),
                    (output_directory / output_name).read_text(encoding="utf-8"),
                )


class EvaluationTests(unittest.TestCase):
    def test_every_public_skill_has_evals(self) -> None:
        expected = {
            "cfdna-discovery",
            "cfdna-replay",
            "cfdna-cancer-screening",
            "cfdna-cancer-profiling",
            "cfdna-cancer-monitoring",
            "cfdna-transplant",
            "cfdna-prenatal",
            "cfdna-tissue-origin",
        }
        observed = {path.stem for path in (ROOT / "evals").glob("*.jsonl")}
        self.assertEqual(observed, expected)
        for path in (ROOT / "evals").glob("*.jsonl"):
            for line in path.read_text(encoding="utf-8").splitlines():
                record = json.loads(line)
                self.assertEqual(record["skill"], path.stem)


if __name__ == "__main__":
    unittest.main()
