---
name: cfdna-cancer-profiling
description: Build an end-to-end cfDNA tumor-profiling Execution Pack for suspected or diagnosed cancer using mutation, copy-number, tumor-fraction, methylation-classification, or tissue-origin signals. Use when the goal is molecular characterization, actionable alteration profiling, cancer or subtype classification, tumor burden, sample triage, or comparison with tumor tissue rather than population screening or longitudinal MRD monitoring.
---

# cfDNA Cancer Profiling

Choose one profiling objective and one primary assay route. Separate molecular characterization from early-detection and longitudinal-monitoring claims.

Read [evidence-policy.md](../_shared/core/evidence-policy.md), [terminology.md](../_shared/core/terminology.md), [execution-standard.md](../_shared/core/execution-standard.md), [route-pack-standard.md](../_shared/core/route-pack-standard.md), [preanalytic-intake.md](../_shared/core/preanalytic-intake.md), and [routes.md](references/routes.md).

## Build the profiling route

1. Classify Plan, Run, or Replay mode.
2. Fix disease context, tissue diagnosis, stage, tumor material, germline/control material, prior treatment, and desired molecular output.
3. Select one primary route: `profiling-targeted-mutation`, `profiling-cnv-tumor-fraction`, or `profiling-methylation-classification`.
4. Search route, method, literature, and dataset records:

```bash
python ../_shared/scripts/query_routes.py --skill cfdna-cancer-profiling
python ../_shared/scripts/query_atlas.py literature --text "tumor fraction"
python ../_shared/scripts/query_atlas.py methods --text "CNV"
```

5. Specify specimen collection, extraction, assay controls, sequencing or molecule-depth contract, reference assets, pipeline revision, and orthogonal confirmation strategy.
6. Model biological signal, clonal hematopoiesis, germline variation, tumor fraction, purity, and technical error as distinct sources.
7. Use matched white-blood-cell or other appropriate control information whenever the selected route depends on somatic mutation attribution.
8. Establish G0–G6 checkpoints and deliver the [cfDNA Execution Pack](../_shared/assets/execution-pack-template.md).

## Targeted-mutation Route Pack

For `profiling-targeted-mutation`, load the versioned pack at `../_shared/routes/packs/profiling-targeted-mutation/route.json`. Require the panel, reference build, UMI source/read structure, UMI type, reportable variant classes, background-error model, and WBC/CHIP policy before proposing a caller. Use its raw-QC entry stage only to validate FASTQ integrity; do not imply that a caller, PoN, consensus, or annotation stage ran unless the selected implementation produced the contracted files and logs.

## Profiling-specific gates

- Target/panel content and reportable variant classes are fixed.
- UMI/duplex behavior and error suppression are defined for low-frequency variants.
- Reference normals, ploidy assumptions, segmentation, and detection limits are explicit for CNV/tumor fraction.
- Marker panel, reference methylomes, classifier revision, and intended class set are locked for methylation classification.
- Tissue–plasma discordance is reported rather than silently resolved.

## Handoff

Route population-level cancer detection to `cfdna-cancer-screening`. Route serial response, recurrence, or MRD to `cfdna-cancer-monitoring`.
