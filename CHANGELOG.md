# Changelog

All notable changes to cfDNA Skills are recorded here.

## 0.3.1 — 2026-08-14

- Added a versioned UMI-aware targeted cfDNA mutation Route Pack with explicit panel, UMI, WBC/CHIP, panel-of-normals, molecule-depth, and low-frequency-variant reporting contracts.
- Added UMI-consensus observability and plasma/WBC attribution compatibility rules.
- Strengthened deterministic raw FASTQ QC with mate-name concordance, ambiguous-base TSV output, configurable Q30 gate, and route-specific provenance.
- Made full Route Pack execution run raw FASTQ QC before Nextflow and require the reference FASTA index during preflight.
- Clarified that `executable-smoke` is not a validated-reference full workflow claim.

## 0.3.0 — 2026-07-17

- Introduced the three-layer Route Pack standard: study design, Protocol Profile, and executable workflow.
- Mapped all 19 routes onto eight reusable workflow archetypes and seven user entry states.
- Added the first executable `screening-fragmentomics-wgs` pack with a locked study/laboratory profile, deterministic FASTQ QC, SVG figures, manuscript text, and SHA-256 provenance.
- Added a Nextflow workflow definition for fastp, BWA-MEM2, samtools/mosdepth, FinaleToolkit fragment length, DELFI, end motifs, optional WPS, and MultiQC.
- Added `run_route.py` for route discovery, preflight, and execution.
- Added cfDNA Bench with 19 route-specific scenarios, a 100-point rubric, and a paired general-AI versus Skills versus executable-Route-Pack protocol.
- Expanded repository validation, tests, architecture documentation, contribution guidance, and bilingual README content.

## 0.2.1 — 2026-07-16

- Replaced repository HTML examples with GitHub-native Markdown reports.
- Updated the artifact renderer, documentation, and tests for Markdown output.

## 0.2.0 — 2026-07-15

- Rebuilt the project as one discovery entry point, one replay engine, and six application skills.
- Added 19 canonical route packs for screening, profiling, monitoring, transplantation, prenatal research, and tissue origin.
- Introduced Discovery Brief, cfDNA Execution Pack, and Replay Report contracts.
- Added a searchable route catalog, route validation, new examples, and domain behavior evals.
- Reworked the bilingual README, ecosystem illustration, installation, documentation, and contribution model.
- Preserved and integrated the 76-record Literature Atlas, Evidence Atlas, and deterministic inspection tools.

## 0.1.0-alpha — 2026-07-14

- Introduced the initial research, reproduction, and inspection skills.
- Added the seed Evidence Atlas, literature exports, deterministic tools, examples, tests, and CI.
