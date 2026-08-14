<p align="center">
  <img src="assets/hero-ecosystem-gpt.png" alt="cfDNA Skills — From samples to reproducible cfDNA results" width="100%">
</p>

<p align="center">
  <a href="https://github.com/T-Zevin/cfDNA-skills/actions/workflows/validate.yml"><img src="https://github.com/T-Zevin/cfDNA-skills/actions/workflows/validate.yml/badge.svg" alt="Validation"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-Apache--2.0-0B7285.svg" alt="Apache-2.0 License"></a>
  <img src="https://img.shields.io/badge/AI%20Skills-8-6F42C1.svg" alt="Eight AI Skills">
  <img src="https://img.shields.io/badge/Canonical%20Routes-19-2357A6.svg" alt="19 canonical routes">
  <img src="https://img.shields.io/badge/Workflow%20Archetypes-8-0F766E.svg" alt="Eight workflow archetypes">
  <img src="https://img.shields.io/badge/Executable%20Route-FASTQ%20QC-D97706.svg" alt="Executable FASTQ QC Route Pack">
  <a href="literature/README.md"><img src="https://img.shields.io/badge/Literature%20Atlas-76%20reviewed-167D8D.svg" alt="76 reviewed literature records"></a>
  <a href="CONTRIBUTING.md"><img src="https://img.shields.io/badge/PRs-welcome-brightgreen.svg" alt="Pull requests welcome"></a>
</p>

<p align="center">
  <strong>An application-first AI skill ecosystem for cfDNA research.</strong><br>
  Ask → Design → Protocol → Run → Report, from a question, specimen, FASTQ/BAM, feature table, public dataset, or paper.
</p>

<p align="center">
  <a href="README_CN.md">中文</a> ·
  <a href="#one-front-door-eight-skills">Skills</a> ·
  <a href="#nineteen-canonical-routes">Routes</a> ·
  <a href="#cfdna-flow">cfDNA Flow</a> ·
  <a href="#cfdna-bench">cfDNA Bench</a> ·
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

Every user enters through the material they actually have:

- an idea;
- stored whole blood, plasma, cfDNA, or a library;
- paired FASTQ;
- BAM/CRAM;
- a feature table;
- a public accession;
- a paper or method to replay.

The selected route then moves through three increasingly fixed layers:

1. **Study design** — the flexible clinical question, population, comparator, timing, batches, and validation architecture.
2. **Protocol Profile** — versioned collection, plasma processing, extraction, library, sequencing, and recorded deviations.
3. **Executable workflow** — locked inputs, versions, references, commands, checkpoints, figures, manuscript text, and provenance.

The agent handles the interview and routing. The Route Pack stabilizes the laboratory and computational implementation.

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

The 19 routes reuse eight workflow archetypes—fragmentomics WGS, targeted variants, methylation, mixture fraction, haplotype, CNV/dosage, enrichment sequencing, and multimodal longitudinal analysis—so the ecosystem can grow without duplicating 19 pipelines. Routes and runtime mappings are stored in [`catalog.json`](skills/_shared/routes/catalog.json) and [`runtime-map.json`](skills/_shared/routes/runtime-map.json).

```bash
python skills/_shared/scripts/query_routes.py --text "early detection"
python skills/_shared/scripts/query_routes.py --skill cfdna-cancer-monitoring
python skills/_shared/scripts/query_routes.py --assay low-pass-wgs --format json
python skills/_shared/scripts/run_route.py list
```

## cfDNA Flow

`screening-fragmentomics-wgs` is the first executable-smoke Route Pack and the reference implementation for the architecture. Its dependency-free raw-FASTQ QC stage is tested in CI; the full Nextflow feature workflow remains a reference-bundle preflight target until it passes declared reference-data checkpoints. It includes:

- a study-design interview and sample-manifest contract;
- a Cristiano et al. 2019-anchored plasma cfDNA WGS Protocol Profile;
- a tested, dependency-free paired-FASTQ QC run;
- a Nextflow definition for fastp, BWA-MEM2, samtools/mosdepth, FinaleToolkit fragment length, DELFI, end motifs, optional WPS, and MultiQC;
- QC tables, SVG figures, Markdown reports, manuscript Methods/Results, and SHA-256 provenance.

Run its bundled smoke test:

```bash
python skills/_shared/scripts/run_route.py run screening-fragmentomics-wgs \
  --stage raw-qc \
  --manifest skills/_shared/routes/packs/screening-fragmentomics-wgs/test/manifest.csv \
  --outdir results/fragmentomics-smoke
```

Inspect any route or preflight a real manifest:

```bash
python skills/_shared/scripts/run_route.py describe screening-fragmentomics-wgs
python skills/_shared/scripts/run_route.py preflight screening-fragmentomics-wgs \
  --stage raw-qc --manifest /path/sample-manifest.csv
```

Route Pack maturity is explicit: `specified`, `protocol-locked`, `executable-smoke`, or `validated-reference`. This makes the next contribution concrete—deepen an existing route from a design contract into a tested reference implementation.

`profiling-targeted-mutation` now has a versioned UMI-aware cfDNA Route Pack. It locks the panel/UMI/WBC/PoN design contract and exposes the same raw-FASTQ QC entry stage, while clearly marking consensus calling, low-VAF validation, and annotation as implementation-specific work still requiring fixtures and reference checkpoints.

## cfDNA Bench

[`cfDNA Bench`](benchmarks/README.md) contains one versioned scenario for every canonical route and covers every entry state. Its paired three-arm protocol compares:

1. the same general AI without cfDNA Skills;
2. the same AI with the Skills and Evidence Atlas;
3. the same AI with Skills plus executable Route Packs.

The 100-point blinded rubric scores routing, study design, protocol fidelity, data readiness, pipeline specificity, execution, scientific concordance, and traceability. See the [benchmark protocol](docs/benchmark-protocol.md).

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

# List, inspect, preflight, or run a versioned Route Pack
python skills/_shared/scripts/run_route.py list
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
| [`benchmarks/`](benchmarks) | Paired general-AI versus Skill/Route-Pack evaluation suite |
| [`docs/`](docs) | Design principles, Atlas schema, and roadmap |
| [`scripts/`](scripts) | Installation, validation, and export builders |
| [`tests/`](tests) | Deterministic tests and fixtures |

## Build on it

cfDNA Skills is designed for reuse and remixing. Contributions can deepen a Route Pack, add a replay checkpoint, benchmark case, literature record, public dataset, workflow adapter, translation, or a specialized derivative skill. Start with [CONTRIBUTING.md](CONTRIBUTING.md).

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
