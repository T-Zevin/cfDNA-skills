<p align="center">
  <img src="assets/hero-ecosystem-gpt.png" alt="cfDNA Skills — From samples to reproducible cfDNA results" width="100%">
</p>

<p align="center">
  <a href="https://github.com/T-Zevin/cfDNA-skills/actions/workflows/validate.yml"><img src="https://github.com/T-Zevin/cfDNA-skills/actions/workflows/validate.yml/badge.svg" alt="Validation"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-Apache--2.0-0B7285.svg" alt="Apache-2.0 License"></a>
  <img src="https://img.shields.io/badge/AI%20Skills-8-6F42C1.svg" alt="Eight AI Skills">
  <img src="https://img.shields.io/badge/Canonical%20Routes-19-2357A6.svg" alt="19 canonical routes">
  <a href="literature/README.md"><img src="https://img.shields.io/badge/Literature%20Atlas-76%20reviewed-167D8D.svg" alt="76 reviewed literature records"></a>
  <a href="CONTRIBUTING.md"><img src="https://img.shields.io/badge/PRs-welcome-brightgreen.svg" alt="Pull requests welcome"></a>
</p>

<p align="center">
  <strong>An application-first AI skill ecosystem for cfDNA research.</strong><br>
  Start with a question, specimen, dataset, or paper. Leave with a routed study design, an executable analysis plan, or an auditable reproduction.
</p>

<p align="center">
  <a href="README_CN.md">中文</a> ·
  <a href="#one-front-door-eight-skills">Skills</a> ·
  <a href="#nineteen-canonical-routes">Routes</a> ·
  <a href="#evidence-atlas">Evidence Atlas</a> ·
  <a href="#quick-start">Quick start</a> ·
  <a href="CONTRIBUTING.md">Contribute</a>
</p>

---

## One front door, eight skills

Most users only need one command: **`$cfdna-discovery`**. It interviews the researcher, identifies the intended use and available material, checks readiness, and hands the task to the correct specialist.

| Role | Skill | What it delivers |
|---|---|---|
| Front door | [`cfdna-discovery`](skills/cfdna-discovery/SKILL.md) | Selects one defensible route and issues a **Discovery Brief** |
| Reproduction engine | [`cfdna-replay`](skills/cfdna-replay/SKILL.md) | Reconstructs a paper or canonical method and issues a **Replay Report** |
| Cancer early detection | [`cfdna-cancer-screening`](skills/cfdna-cancer-screening/SKILL.md) | Designs screening, multicancer detection, or nodule-triage workflows |
| Tumor characterization | [`cfdna-cancer-profiling`](skills/cfdna-cancer-profiling/SKILL.md) | Designs mutation, CNV, methylation, and tumor-fraction workflows |
| Longitudinal oncology | [`cfdna-cancer-monitoring`](skills/cfdna-cancer-monitoring/SKILL.md) | Designs MRD, recurrence, response, and resistance workflows |
| Transplantation | [`cfdna-transplant`](skills/cfdna-transplant/SKILL.md) | Designs donor-derived cfDNA and allograft-injury workflows |
| Prenatal research | [`cfdna-prenatal`](skills/cfdna-prenatal/SKILL.md) | Designs fetal-fraction, aneuploidy, and monogenic prenatal workflows |
| Tissue and cell origin | [`cfdna-tissue-origin`](skills/cfdna-tissue-origin/SKILL.md) | Designs tissue-of-origin, nucleosome, cfChIP, and organ-injury workflows |

```mermaid
flowchart LR
    U["Question · specimen · data · paper"] --> D["cfDNA Discovery"]
    D --> S["Cancer Screening"]
    D --> P["Cancer Profiling"]
    D --> M["Cancer Monitoring"]
    D --> T["Transplant"]
    D --> N["Prenatal"]
    D --> O["Tissue Origin"]
    R["cfDNA Replay"] <--> D
    A[("Evidence Atlas")] --> D
    A --> R
    A --> S
    A --> P
    A --> M
    A --> T
    A --> N
    A --> O
```

## The operating model

Each domain skill supports the same three entry modes:

- **Plan** — design sampling, processing, assay, sequencing, analysis, and validation before data exist.
- **Run** — inspect existing specimens or files and turn them into an analysis-ready execution plan.
- **Replay** — reproduce a canonical method on public or local data before extending it to a new study.

The system produces three reusable artifacts:

1. **Discovery Brief** — the selected route, decisive assumptions, readiness gates, and exact handoff.
2. **cfDNA Execution Pack** — specimen-to-result protocol, pipeline contract, checkpoints, validation plan, and deliverables.
3. **Replay Report** — paper-to-implementation reconstruction, checkpoint ladder, equivalence assessment, and results ledger.

## Nineteen canonical routes

The public interface stays small while the route catalog carries the domain detail. The first release includes 19 route packs across six applications:

| Domain | Included route families |
|---|---|
| Cancer screening | low-pass WGS fragmentomics; methylation screening; multimodal screening |
| Cancer profiling | targeted mutation profiling; genome-wide CNV/tumor fraction; methylation profiling |
| Cancer monitoring | tumor-informed MRD; tumor-naive monitoring; serial response/resistance |
| Transplant | kidney, heart, lung, and liver donor-derived cfDNA |
| Prenatal | aneuploidy, fetal fraction, and monogenic prenatal research |
| Tissue origin | nucleosome/WPS, methylation deconvolution, and cfChIP/cell-state inference |

Routes are stored in [`skills/_shared/routes/catalog.json`](skills/_shared/routes/catalog.json) and can be queried deterministically:

```bash
python skills/_shared/scripts/query_routes.py --text "early detection"
python skills/_shared/scripts/query_routes.py --skill cfdna-cancer-monitoring
python skills/_shared/scripts/query_routes.py --assay low-pass-wgs --format json
```

## Quick start

### Install for Codex

```bash
git clone https://github.com/T-Zevin/cfDNA-skills.git
cd cfDNA-skills
bash scripts/install-codex-skills.sh
```

Start at the front door:

```text
Use $cfdna-discovery. I have 50 liver-cancer cases, 50 healthy controls,
and 5× paired-end plasma WGS. Choose the strongest route and tell me exactly
what information, analysis, controls, and validation I need next.
```

Or call a specialist directly:

```text
Use $cfdna-cancer-monitoring to design a tumor-informed longitudinal MRD study.
```

```text
Use $cfdna-replay to reproduce this paper's WPS and end-motif analyses,
including inputs, parameters, checkpoints, expected outputs, and equivalence tests.
```

Check that an installed copy matches the repository:

```bash
bash scripts/install-codex-skills.sh --check
```

For other skill-enabled agents, install `skills/_shared` and all eight `skills/cfdna-*` directories as siblings.

## Evidence Atlas

The shared [`Evidence Atlas`](skills/_shared/atlas) connects routes to methods, datasets, compatibility rules, and primary literature. The public [cfDNA Literature Atlas](literature/README.md) currently contains **76 reviewed records from 1997–2025**.

| Use it as | Open |
|---|---|
| GitHub reading map | [Markdown index](literature/cfdna-literature-index.md) |
| Filterable research table | [Excel workbook](literature/cfdna-literature-index.xlsx) |
| R/Python/database input | [TSV index](literature/cfdna-literature-index.tsv) |
| Reference-manager library | [BibTeX](literature/references.bib) |
| Agent knowledge source | [JSONL registry](skills/_shared/atlas/literature.jsonl) |

Search locally:

```bash
python skills/_shared/scripts/query_atlas.py methods --text fragment --input-format bam
python skills/_shared/scripts/query_atlas.py datasets --disease cancer
python skills/_shared/scripts/query_atlas.py literature --topic methylation --role method
```

## Deterministic companion tools

```bash
# Audit sample manifests and cohort structure
python skills/cfdna-discovery/scripts/audit_manifest.py sample_manifest.csv

# Inspect BAM/CRAM integrity and alignment metadata
python skills/cfdna-discovery/scripts/inspect_alignment.py sample.bam

# Inventory paper-code artifacts, environments, licenses, and checksums
python skills/cfdna-replay/scripts/inventory_repository.py paper-code --format markdown

# Render a structured output as GitHub-ready Markdown
python skills/_shared/scripts/render_artifact.py input.json output.md
```

## Examples

| Artifact | Scenario | View |
|---|---|---|
| Discovery Brief | 50 HCC cases, 50 controls, 5× WGS | [Markdown](examples/outputs/discovery-brief.md) · [JSON](examples/inputs/discovery-hcc.json) |
| cfDNA Execution Pack | Fragmentomics screening route | [Markdown](examples/outputs/screening-execution-pack.md) · [JSON](examples/inputs/screening-fragmentomics.json) |
| Replay Report | WPS and end-motif reconstruction | [Markdown](examples/outputs/replay-report.md) · [JSON](examples/inputs/replay-wps.json) |

## Repository map

| Directory | Purpose |
|---|---|
| [`skills/`](skills) | Eight public skills plus shared route, evidence, schema, and tool layers |
| [`literature/`](literature) | Human- and machine-readable cfDNA literature index |
| [`examples/`](examples) | Rendered examples of the three standard artifacts |
| [`evals/`](evals) | Behavioral cases for routing and domain decisions |
| [`docs/`](docs) | Design principles, Atlas schema, and roadmap |
| [`scripts/`](scripts) | Installation, validation, and export builders |
| [`tests/`](tests) | Deterministic tests and fixtures |

## Build on it

cfDNA Skills is designed for reuse and remixing. Contributions can add a route pack, replay checkpoint, benchmark case, literature record, public dataset, workflow adapter, translation, or a specialized derivative skill. Start with [CONTRIBUTING.md](CONTRIBUTING.md).

## Quality and testing

```bash
python scripts/validate_repo.py
python -m unittest discover -s tests -v
```

## Citation

If cfDNA Skills supports your work, cite this repository together with the original methods, software, and datasets used in the analysis. Citation metadata are available in [`CITATION.cff`](CITATION.cff).

## License

cfDNA Skills is released under the **[Apache License 2.0](LICENSE)**. You may use, modify, distribute, and build academic or commercial derivatives under its terms.

---

<p align="center">
  Initiated by <strong>T-Zevin</strong> · Built for the cfDNA research community
</p>
