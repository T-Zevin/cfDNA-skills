<p align="center">
  <img src="assets/hero.svg" alt="cfDNA Skills" width="100%">
</p>

<p align="center">
  <strong>Auditable AI skills for cfDNA research, reproduction, and data readiness.</strong><br>
  <a href="README.md">中文</a> · <a href="docs/design-principles.md">Design principles</a> · <a href="CONTRIBUTING.md">Contribute</a>
</p>

> **Status: 0.1.0-alpha.** This public preview is for research use and community development. It does not replace primary papers, software documentation, statistical review, or clinical judgment.

## More than a directory of cfDNA tools

cfDNA Skills is designed to answer three consequential questions:

1. Which claims are defensible for the available cohort, data, and budget?
2. Can a published method be reproduced equivalently, and which definitions or artifacts are missing?
3. Can the available FASTQ, BAM, CRAM, or sample manifest support the intended analysis?

Every artifact separates **Verified / Inferred / Assumed / Unknown** information and classifies analyses as **Supported / Conditional / Exploratory / Unsupported**.

## Three skills, three signature artifacts

| Skill | Purpose | Signature artifact |
|---|---|---|
| [`cfdna-research`](skills/cfdna-research/SKILL.md) | Study design, method prioritization, public-data reuse, budget and validation planning | **cfDNA Research Passport** |
| [`cfdna-reproduce`](skills/cfdna-reproduce/SKILL.md) | Reconstruct executable protocols from papers, supplements, and code; judge implementation equivalence | **Reproducibility Passport** |
| [`cfdna-inspect`](skills/cfdna-inspect/SKILL.md) | Audit manifests and sequence files for readiness, leakage, confounding, and missing metadata | **Data Readiness Certificate** |

They share a versioned **Evidence Atlas** containing method and dataset seeds, compatibility rules, an evidence policy, and controlled terminology. The alpha registry is intentionally a reviewed seed set, not a claim of completeness.

## Install for Codex

```bash
git clone https://github.com/T-Zevin/cfDNA-skills.git
cd cfDNA-skills
bash scripts/install-codex-skills.sh
```

Example prompts:

```text
Use $cfdna-research to create a Research Passport for 50 liver-cancer cases,
50 healthy controls, and 5× paired-end WGS.
```

```text
Use $cfdna-reproduce to reconstruct the paper's WPS and end-motif analyses,
separating reported definitions, code behavior, and inferred steps.
```

```text
Use $cfdna-inspect to audit this BAM and sample_manifest.csv and issue a
Data Readiness Certificate.
```

For Claude Code or another agent that supports `SKILL.md`, install `skills/_shared` and all `skills/cfdna-*` folders as siblings. Agent support and permissions vary, so validate the repository and review tool access before use.

## Deterministic companion tools

```bash
python skills/_shared/scripts/query_atlas.py methods --text fragment --input-format bam
python skills/_shared/scripts/validate_atlas.py
python skills/cfdna-inspect/scripts/audit_manifest.py sample_manifest.csv
python skills/cfdna-inspect/scripts/inspect_alignment.py sample.bam
python skills/cfdna-reproduce/scripts/inventory_repository.py paper-code --format markdown
```

Rendered examples:

- [Research Passport](examples/outputs/research-passport.html)
- [Reproducibility Passport](examples/outputs/reproducibility-passport.html)
- [Data Readiness Certificate](examples/outputs/data-readiness-certificate.html)

## Contributing and derivatives

Forks, disease-specific derivatives, new Evidence Atlas records, failure cases, and cross-implementation tests are welcome. New evidence records must cite a primary paper, official repository, or registered data source. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Author, citation, and license

Initiated by **T-Zevin**. Citation metadata are in [CITATION.cff](CITATION.cff).

Original repository content is licensed under [Apache License 2.0](LICENSE). Indexed third-party software and data retain their original licenses and data-use terms; cite the original methods and implementations used in your work.
