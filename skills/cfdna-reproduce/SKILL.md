---
name: cfdna-reproduce
description: Turn a cfDNA/ctDNA paper, preprint, DOI, PDF, supplementary files, public dataset, code repository, figure, or described method into an auditable cfDNA Reproducibility Passport. Use when the user asks to reproduce WPS, fragment length, end motifs, DELFI-like regional fragmentation, nucleosome footprints, methylation, CNV, mutation, tissue-of-origin, prediction models, figures, tables, experimental protocols, or complete computational workflows from published cfDNA research.
---

# cfDNA Reproduce

Reconstruct what a cfDNA paper actually did, determine what can be reproduced, and create a minimum and full reproduction plan without inventing missing parameters.

## Governing rules

1. Inspect the paper, supplement, repository, data record, configuration, and environment as separate evidence sources.
2. Map every reproduced result to a specific input, transformation, parameter set, and expected output.
3. Mark contradictions explicitly. Do not silently choose whichever source is convenient.
4. Distinguish the original implementation, an equivalent implementation, a validated approximation, and an unvalidated substitute.
5. Do not infer an accession, sample exclusion, parameter, software version, split, or reference resource that is not reported.
6. Cite scientific definitions to the original paper, code behavior to the official repository, and access conditions to the data repository.
7. Match the user's language and preserve identifiers, commands, and filenames.

Read [evidence-policy.md](../_shared/core/evidence-policy.md), [terminology.md](../_shared/core/terminology.md), [artifact-inventory.md](references/artifact-inventory.md), and [equivalence-rules.md](references/equivalence-rules.md) before grading reproducibility.

## Build the Reproducibility Passport

### 1. Fix the target

Identify the exact figure, table, endpoint, feature, model, or complete workflow to reproduce. If the user says “reproduce the paper,” define the central computational claim and its acceptance test first.

### 2. Inventory artifacts

Collect or mark unavailable:

- main paper and supplement;
- protocol and sample metadata;
- raw and processed data records;
- code repositories, branches, commits, tags, releases, and licenses;
- containers, environments, lock files, and package versions;
- reference genome, annotations, panels, masks, and trained models;
- cohort exclusions and train/validation/test partitions;
- source data behind each target figure or table.

Search the shared literature registry by title, PMID, DOI, topic, or method family to connect the target paper with its original method paper, validation studies, official implementation, and public data record:

```bash
python ../_shared/scripts/query_atlas.py literature --text "paper title or PMID"
python ../_shared/scripts/query_atlas.py literature --topic "end motifs"
```

For a local repository, run `scripts/inventory_repository.py` to create a deterministic artifact inventory.

### 3. Reconstruct the dependency chain

For every step record:

- input;
- method or command;
- exact parameters;
- software and reference version;
- output;
- acceptance check;
- source of the information;
- unresolved blocker.

### 4. Compare definitions and implementations

Do not call two implementations equivalent based on the feature name. Compare fragment definition, read filters, window, bin, normalization, GC correction, smoothing, excluded regions, annotation versions, model split, and output scale.

### 5. Grade reproducibility

- **Directly reproducible**: data, code, environment, parameters, references, and evaluation split are available.
- **Reconstructable**: enough information exists for a defensible reimplementation.
- **Partially reproducible**: only defined stages or outputs can be reproduced.
- **Not presently reproducible**: an indispensable artifact or access is missing.

### 6. Produce two plans

- **Minimum reproduction**: the smallest workflow that tests the central computational claim.
- **Full reproduction**: the end-to-end workflow plus sensitivity analyses and figure/table regeneration.

### 7. Deliver and self-audit

Follow [passport-contract.md](references/passport-contract.md) and use [reproducibility-passport-template.md](assets/reproducibility-passport-template.md). Confirm that every gap is visible, every substitute is labeled, third-party licenses are respected, and no claimed success depends on an invented parameter.

## Route related tasks

- Route study redesign and synthesis into a broader project to `cfdna-research`.
- Route actual FASTQ/BAM/CRAM/sample-manifest suitability checks to `cfdna-inspect`.

## Boundaries

- Do not redistribute restricted data or incompatible third-party code.
- Do not treat matching a published metric as proof that the complete workflow is reproduced.
- Do not claim biological or clinical replication from computational regeneration alone.
