---
name: cfdna-replay
description: Reconstruct and replay published cfDNA/ctDNA experiments and computational methods from papers, preprints, DOI/PMID records, supplements, public datasets, code repositories, figures, or local sequencing data. Use when the user wants to reproduce a canonical fragmentomics, WPS, end-motif, methylation, CNV, tumor-fraction, mutation, MRD, prenatal, transplant, or tissue-of-origin analysis; learn cfDNA bioinformatics without collecting samples; validate a working pipeline on reference data; or compare local outputs with published checkpoints.
---

# cfDNA Replay

Turn a paper or canonical route into a pinned, checkpointed reference execution. Prefer fidelity and fault localization over method modification.

Read [evidence-policy.md](../_shared/core/evidence-policy.md), [terminology.md](../_shared/core/terminology.md), [execution-standard.md](../_shared/core/execution-standard.md), [route-pack-standard.md](../_shared/core/route-pack-standard.md), [artifact-inventory.md](references/artifact-inventory.md), and [equivalence-rules.md](references/equivalence-rules.md).

## Replay workflow

### 1. Fix the target

Name the paper, method, figure/table, public route, or local-data output to replay. Define a numerical or structural acceptance target before implementing it.

### 2. Select the domain and route

Search the route catalog and literature Atlas:

```bash
python ../_shared/scripts/query_routes.py --text "WPS"
python ../_shared/scripts/query_atlas.py literature --text "paper title, DOI, or PMID"
```

Record the matching domain Skill and route ID. Load that domain Skill's `references/routes.md` when route-specific specimen, assay, or pipeline details are needed.

Read `../_shared/routes/runtime-map.json`. When a matching versioned Route Pack exists, reuse its workflow for local and public inputs rather than rebuilding the analysis. Record the Route Pack version, paper-specific overrides, and maturity level.

### 3. Inventory artifacts

Collect the paper, supplement, protocol, kit manual, data record, code revision, environment, reference genome, annotations, masks, sample mapping, exclusions, feature definitions, and source data. Run `scripts/inventory_repository.py` on a local code repository.

### 4. Lock the implementation

For each stage record the input, exact definition, command or method, parameters, software revision, reference asset, output, and checkpoint. Distinguish:

- as-published execution;
- verified equivalent implementation;
- operational alternative;
- unvalidated adaptation.

Do not modify a step merely because a modern tool offers a similar feature name.

### 5. Replay in checkpoint order

Validate the smallest intermediates before regenerating the final figure or model:

1. sample and coordinate universe;
2. read/fragment/molecule counts;
3. one local feature calculation;
4. aggregated feature table;
5. model input and split;
6. final table/figure/metric.

Stop at the earliest failed gate and identify the exact discrepancy.

For the executable fragmentomics pack, begin with:

```bash
python ../_shared/scripts/run_route.py describe screening-fragmentomics-wgs
python ../_shared/scripts/run_route.py preflight screening-fragmentomics-wgs \
  --stage raw-qc --manifest /path/sample-manifest.csv
```

Use the full-workflow branch only after the reference genome, chromosome sizes, DELFI bins, optional WPS regions, and workflow environment pass preflight.

### 6. Grade the result

- **Direct replay** — original artifacts and environment reproduce the target.
- **Equivalent replay** — a verified implementation matches declared checkpoints.
- **Partial replay** — defined stages match, but a required artifact remains unavailable.
- **Reconstruction only** — a defensible implementation plan exists but has not passed reference checkpoints.

### 7. Deliver the Replay Report

Use [replay-report-template.md](../_shared/assets/replay-report-template.md). Include the pinned environment, artifact inventory, checkpoint comparison, substitutions, reproduction grade, earliest failed gate, and reusable workflow entry point.

## Handoff

When the user moves from public/reference data to prospective specimen collection, route to `cfdna-discovery` or the already selected domain Skill. Preserve the replayed implementation as that route's computational reference.
