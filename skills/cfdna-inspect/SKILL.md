---
name: cfdna-inspect
description: Inspect cfDNA/ctDNA FASTQ, BAM, CRAM, SAM headers, alignment summaries, fragment files, sample manifests, experimental metadata, and workflow configurations, then issue a cfDNA Data Readiness Certificate. Use when the user asks whether data can support fragment length, end motifs, WPS, DELFI-like fragmentation, nucleosome profiling, CNV, tumor fraction, methylation, mutation, MRD, tissue-of-origin, or machine-learning analyses; what metadata or files are missing; or whether batch confounding, participant leakage, or protocol incompatibility threatens the study.
---

# cfDNA Inspect

Combine deterministic local checks with scientific interpretation. Issue a readiness decision for each requested analysis instead of a generic QC summary.

## Governing rules

1. Inspect locally available artifacts before asking the user to describe them.
2. Do not infer library preparation, physical fragment ends, duplicate policy, reference build, or sample relationships from filenames alone.
3. Separate file integrity, observable signal, cohort validity, and intended claim.
4. Classify every requested analysis as **Ready**, **Conditional**, **Exploratory**, or **Not ready**.
5. For every uncertainty, provide a check that can resolve it and the consequence if unresolved.
6. Treat outcome-batch, outcome-site, outcome-biofluid, and participant-split leakage as design problems, not routine warnings.
7. Keep human genomic data local unless the user explicitly authorizes transfer.
8. Match the user's language while preserving commands, fields, and identifiers.

Read [evidence-policy.md](../_shared/core/evidence-policy.md), [terminology.md](../_shared/core/terminology.md), [alignment-readiness.md](references/alignment-readiness.md), and [manifest-readiness.md](references/manifest-readiness.md).

## Run the inspection

### 1. Inventory inputs

Record available FASTQ/BAM/CRAM/fragment files, indexes, references, sample manifest, participant map, clinical metadata, pre-analytical fields, workflow configurations, QC outputs, and requested analyses.

### 2. Run deterministic checks

- Run `scripts/audit_manifest.py` on CSV/TSV manifests.
- Run `scripts/inspect_alignment.py` on BAM/CRAM when `samtools` is available, or on a saved SAM header with `--header-file`.
- Keep raw findings separate from scientific interpretation.

### 3. Audit observability

For each requested signal confirm:

- whether the file contains the necessary read or fragment information;
- whether preprocessing preserved that information;
- whether the library protocol could alter it;
- whether depth and genomic coverage are adequate for the proposed aggregation;
- whether required references and metadata exist;
- whether cohorts and batches permit the intended comparison.

### 4. Build the compatibility matrix

Use the shared [compatibility rules](../_shared/atlas/compatibility-rules.json). When a readiness decision depends on a published signal definition or assay requirement, search the shared literature registry for the original method and validation evidence. Do not treat the Atlas as exhaustive; verify method-specific requirements in primary documentation.

### 5. Deliver the certificate

Follow [certificate-contract.md](references/certificate-contract.md) and use [data-readiness-certificate-template.md](assets/data-readiness-certificate-template.md). Include raw-check provenance and a machine-readable findings block.

### 6. Self-audit

Confirm that:

- no readiness claim depends on an unknown file property;
- paired-end requirements are explicit;
- reference build and contig convention are known;
- duplicate and fragment definitions are known;
- CRAM references are available;
- participants do not cross partitions;
- outcome is not inseparable from technical batch;
- pre-analytical incompatibilities are visible;
- “Ready” refers only to the named analysis and claim.

## Route related tasks

- Route paper-derived input requirements to `cfdna-reproduce`.
- Route study redesign and final analysis prioritization to `cfdna-research`.

## Boundaries

- Do not upload identifiable or human genomic data without explicit authorization.
- Do not equate a technically valid BAM with a clinically valid study.
- Do not run destructive modifications on source files; write reports and derived checks separately.
