# Roadmap

## 0.2 — Application-first ecosystem

- One discovery entry point, one replay engine, and six application skills
- Nineteen canonical routes across oncology, transplantation, prenatal research, and tissue origin
- Discovery Brief, cfDNA Execution Pack, and Replay Report contracts
- Shared Evidence Atlas and public 76-record Literature Atlas
- Manifest, alignment-header, repository, route, schema, and export validation
- Bilingual documentation, rendered examples, behavior evals, tests, and installation script

## 0.3 — Executable Route Pack architecture

- Three-layer Route Pack standard: study design, Protocol Profile, executable workflow
- Seven user entry states from idea and specimens to public-data and paper replay
- Eight reusable workflow archetypes mapped to all 19 routes
- First executable `screening-fragmentomics-wgs` pack with FASTQ QC, SVG figures, manuscript text, and provenance
- Nextflow definition for alignment, BAM QC, fragment length, DELFI, end motifs, optional WPS, and MultiQC
- cfDNA Bench with one scenario per route and a paired three-arm evaluation protocol

## 0.4 — Full reference validation

- Frozen public benchmark inputs with expected intermediate outputs
- Cross-implementation concordance for WPS, end motifs, fragmentation ratios, CNV, methylation, and tumor fraction
- Replay grading backed by executable checkpoint tests
- Promote the fragmentomics pack from `executable-smoke` to `validated-reference`
- Implement a second archetype, prioritizing targeted variants or methylation

## 0.5 — Broader workflow adapters

- Structured exports for Nextflow, Snakemake, WDL, and report systems
- Privacy-preserving local inspection adapters
- Optional interfaces built on the same route and artifact contracts

## Long-term direction

Become the community-maintained discovery and reproducibility layer for cfDNA research: one memorable front door, broad application coverage, executable canonical routes, and an evidence base that improves through open review.
