<p align="center">
  <img src="assets/hero-gpt.png" alt="cfDNA Skills — Research, Reproduce, Inspect" width="100%">
</p>

<p align="center">
  <a href="https://github.com/T-Zevin/cfDNA-skills/actions/workflows/validate.yml"><img src="https://github.com/T-Zevin/cfDNA-skills/actions/workflows/validate.yml/badge.svg" alt="Validation"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-Apache--2.0-0B7285.svg" alt="Apache-2.0 License"></a>
  <img src="https://img.shields.io/badge/AI%20Skills-3-6F42C1.svg" alt="Three AI Skills">
  <a href="literature/README.md"><img src="https://img.shields.io/badge/Literature%20Atlas-76%20reviewed-167D8D.svg" alt="76 reviewed literature records"></a>
  <a href="CONTRIBUTING.md"><img src="https://img.shields.io/badge/PRs-welcome-brightgreen.svg" alt="Pull requests welcome"></a>
</p>

<p align="center">
  <strong>AI skills and a curated evidence atlas for cfDNA research.</strong><br>
  Design stronger studies, reconstruct published methods, and establish data readiness from one extensible system.
</p>

<p align="center">
  <a href="README_CN.md">中文</a> ·
  <a href="#the-three-skills">Skills</a> ·
  <a href="#literature-atlas">Literature</a> ·
  <a href="#evidence-atlas">Evidence Atlas</a> ·
  <a href="#examples">Examples</a> ·
  <a href="CONTRIBUTING.md">Contribute</a>
</p>

---

## The three skills

| | Skill | What it does | Signature output |
|---|---|---|---|
| 🧭 | [`cfdna-research`](skills/cfdna-research/SKILL.md) | Designs cfDNA studies, prioritizes compatible methods, discovers reusable datasets, and builds validation strategies | **cfDNA Research Passport** |
| 🔁 | [`cfdna-reproduce`](skills/cfdna-reproduce/SKILL.md) | Reconstructs computational and experimental methods from papers, supplements, data records, and code repositories | **Reproducibility Passport** |
| 🔍 | [`cfdna-inspect`](skills/cfdna-inspect/SKILL.md) | Inspects manifests, FASTQ/BAM/CRAM metadata, batch structure, file provenance, and analysis compatibility | **Data Readiness Certificate** |

Together they create a continuous research loop:

```mermaid
flowchart LR
    Q[Research question] --> R[cfDNA Research]
    P[Paper or protocol] --> X[cfDNA Reproduce]
    D[Data and metadata] --> I[cfDNA Inspect]
    A[(Evidence Atlas)] --> R
    A --> X
    A --> I
    X --> R
    I --> R
    R --> O[Decision-ready study plan]
```

## Why cfDNA Skills

- **Domain-native reasoning** — fragmentomics, nucleosome footprints, end motifs, methylation, CNV, tumor fraction, mutation, MRD, tissue of origin, early detection, monitoring, prenatal, and transplant applications.
- **Decision-ready artifacts** — every task becomes a structured Passport or Certificate that can be reviewed, shared, versioned, and rendered.
- **Evidence provenance** — recommendations connect to original papers, official repositories, software versions, access conditions, and verification dates.
- **Compatibility intelligence** — method selection is matched to assay design, file type, fragment observability, reference resources, cohort structure, and intended use.
- **Deterministic companion tools** — repeatable checks for manifests, alignment headers, repositories, schemas, and Atlas records complement agent reasoning.
- **Built for extension** — laboratories and developers can add disease-specific knowledge, datasets, quality rules, workflow adapters, and new cfDNA skills.

## Quick start

### Codex

```bash
git clone https://github.com/T-Zevin/cfDNA-skills.git
cd cfDNA-skills
bash scripts/install-codex-skills.sh
```

Then call a skill directly:

```text
Use $cfdna-research to create a Research Passport for 50 liver-cancer cases,
50 healthy controls, and 5× paired-end WGS.
```

```text
Use $cfdna-reproduce to reconstruct the paper's WPS and end-motif analyses,
including definitions, dependencies, intermediate outputs, and acceptance tests.
```

```text
Use $cfdna-inspect to inspect this BAM and sample_manifest.csv and issue a
Data Readiness Certificate for DELFI-like fragmentation analysis.
```

Check that the installed skills match the repository:

```bash
bash scripts/install-codex-skills.sh --check
```

### Other skill-enabled agents

Install `skills/_shared` and all `skills/cfdna-*` directories as siblings in the agent's skill directory. The shared structure gives every skill access to the same evidence policy, terminology, Atlas, schemas, and deterministic tools.

## Repository map

| Directory | Purpose |
|---|---|
| [`skills/`](skills) | The three public skills plus their shared evidence, schemas, and tools |
| [`literature/`](literature) | Browsable, spreadsheet, TSV, BibTeX, and machine-readable literature index |
| [`examples/`](examples) | Ready-to-open examples of each signature artifact |
| [`evals/`](evals) | Behavioral evaluation cases for the three skills |
| [`docs/`](docs) | Design principles, Atlas schema, and roadmap |
| [`scripts/`](scripts) | Installation, validation, and export builders |
| [`tests/`](tests) | Deterministic tests and fixtures |

## Signature outputs

### cfDNA Research Passport

A compact study dossier containing the research objective, available evidence, feasibility envelope, method priorities, dataset candidates, validation architecture, risk controls, and next actions.

### Reproducibility Passport

A paper-to-protocol reconstruction containing the artifact inventory, dependency chain, parameter map, implementation-equivalence matrix, minimum reproduction, full reproduction, and acceptance criteria.

### Data Readiness Certificate

An analysis-specific readiness record containing file and metadata findings, compatibility decisions, cohort structure, technical requirements, and release conditions.

## Literature Atlas

The [cfDNA Literature Atlas](literature/README.md) turns the field's core literature into a reusable product layer: **76 reviewed records from 1997–2025**, classified as landmarks, methods, independent validations, benchmarks, resources, guidance, and reviews.

| Use it as | Open |
|---|---|
| GitHub reading map | [Markdown index](literature/cfdna-literature-index.md) |
| Filterable research table | [Excel workbook](literature/cfdna-literature-index.xlsx) |
| R/Python/database input | [TSV index](literature/cfdna-literature-index.tsv) |
| Reference-manager library | [BibTeX](literature/references.bib) |
| Agent knowledge source | [JSONL registry](skills/_shared/atlas/literature.jsonl) |

Each record connects the paper to its practical role, topic, application, assay, DOI, PubMed record, and—when available—official code and data.

## Evidence Atlas

The shared [`Evidence Atlas`](skills/_shared/atlas) is the knowledge backbone of cfDNA Skills. It currently includes:

- method records with signal families, inputs, outputs, implementations, licenses, requirements, and quality considerations;
- dataset records with cohorts, assays, accessions, access conditions, reuse scenarios, and source links;
- literature records linking landmark evidence, methods, validations, benchmarks, resources, code, and data;
- compatibility rules that connect scientific questions to required data and metadata;
- structured schemas and controlled decision terminology.

Search it locally:

```bash
python skills/_shared/scripts/query_atlas.py methods --text fragment --input-format bam
python skills/_shared/scripts/query_atlas.py datasets --disease cancer
python skills/_shared/scripts/query_atlas.py literature --topic methylation --role method
python skills/_shared/scripts/validate_atlas.py
```

See the [Atlas schema and review guide](docs/atlas-schema.md) to add literature, a method, a dataset, or a compatibility rule.

## Deterministic tools

```bash
# Audit duplicate IDs, participant splits, batch structure, balance, and metadata
python skills/cfdna-inspect/scripts/audit_manifest.py sample_manifest.csv

# Inspect BAM/CRAM integrity and alignment metadata with samtools
python skills/cfdna-inspect/scripts/inspect_alignment.py sample.bam

# Inventory paper-code artifacts, environments, licenses, and SHA-256 checksums
python skills/cfdna-reproduce/scripts/inventory_repository.py paper-code --format markdown

# Render a structured Passport or Certificate as standalone HTML
python skills/_shared/scripts/render_artifact.py input.json output.html
```

## Examples

| Artifact | Scenario | View |
|---|---|---|
| Research Passport | 50 HCC cases, 50 healthy controls, 5× WGS | [HTML](examples/outputs/research-passport.html) · [JSON](examples/inputs/research-hcc.json) |
| Reproducibility Passport | WPS and end-motif reconstruction | [HTML](examples/outputs/reproducibility-passport.html) · [JSON](examples/inputs/reproduce-wps.json) |
| Data Readiness Certificate | BAM readiness for fragmentomics | [HTML](examples/outputs/data-readiness-certificate.html) · [JSON](examples/inputs/inspect-bam.json) |

## Build on it

cfDNA Skills is designed for community extension. You can:

- add a high-value paper, method, or public dataset to the Evidence Atlas;
- build a cancer-, assay-, or workflow-specific derivative skill;
- contribute benchmark cases and cross-implementation comparisons;
- connect the structured outputs to Nextflow, Snakemake, WDL, reports, or web applications;
- translate and adapt the skill suite for your own research community.

Start with [CONTRIBUTING.md](CONTRIBUTING.md), the [design principles](docs/design-principles.md), and the [roadmap](docs/roadmap.md).

## Quality and testing

The repository includes skill-format validation, Atlas validation, deterministic unit tests, behavior evals, local installation checks, and GitHub Actions CI.

```bash
python scripts/validate_repo.py
python -m unittest discover -s tests -v
```

## Citation

If cfDNA Skills supports your work, cite this repository together with the original methods, software, and datasets used in the analysis. Citation metadata are available in [`CITATION.cff`](CITATION.cff).

## License

cfDNA Skills is released under the **[Apache License 2.0](LICENSE)**. You may use, modify, distribute, and build commercial or academic derivatives under its terms.

The Evidence Atlas preserves direct links to original projects and data repositories so their citations, licenses, and access conditions remain discoverable throughout the research workflow.

---

<p align="center">
  Initiated by <strong>T-Zevin</strong> · Built for the cfDNA research community
</p>
