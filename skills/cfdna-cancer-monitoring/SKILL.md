---
name: cfdna-cancer-monitoring
description: Build an end-to-end longitudinal cfDNA Execution Pack for molecular residual disease, postoperative recurrence surveillance, treatment response, resistance, progression, or serial tumor-burden assessment. Use when multiple time points are planned or available and the route may be tumor-informed, tumor-naive, fixed-panel, personalized-variant, CNV/tumor-fraction, methylation, or fragmentomic monitoring.
---

# cfDNA Cancer Monitoring

Design the study around time, baseline, and within-participant change. Do not treat repeated samples as independent participants.

Read [evidence-policy.md](../_shared/core/evidence-policy.md), [terminology.md](../_shared/core/terminology.md), [execution-standard.md](../_shared/core/execution-standard.md), [route-pack-standard.md](../_shared/core/route-pack-standard.md), [preanalytic-intake.md](../_shared/core/preanalytic-intake.md), and [routes.md](references/routes.md).

## Build the monitoring route

1. Classify Plan, Run, or Replay mode.
2. Fix the clinical landmark, baseline, sampling schedule, treatment windows, outcome definition, follow-up, and action-free research endpoint.
3. Establish whether tumor tissue or validated patient-specific variants exist.
4. Select `monitoring-tumor-informed-mrd`, `monitoring-tumor-naive-panel`, or `monitoring-longitudinal-burden`.
5. Search the route and evidence catalogs:

```bash
python ../_shared/scripts/query_routes.py --skill cfdna-cancer-monitoring
python ../_shared/scripts/query_atlas.py literature --text "molecular residual disease"
```

6. Lock sample time windows, minimum plasma/input, assay revision, molecule-depth or genome-depth target, positivity rule, serial aggregation rule, and censoring.
7. Keep all samples from one participant in the same model partition. Represent missing time points and therapy changes explicitly.
8. Define technical controls, WBC/CH handling, negative controls, and orthogonal confirmation.
9. Deliver the [cfDNA Execution Pack](../_shared/assets/execution-pack-template.md) with per-time-point and participant-level checkpoints.

## Monitoring-specific gates

- The molecular target and positivity rule are fixed before outcome analysis.
- Baseline and postoperative/on-treatment windows are clinically interpretable.
- Repeated measures, limits of detection, and below-detection results are handled explicitly.
- Tumor-informed and tumor-naive evidence are not merged as if equivalent.
- The training, threshold selection, and independent validation populations remain separate.

## Handoff

Route one-time molecular characterization to `cfdna-cancer-profiling`. Route tumor-naive population screening to `cfdna-cancer-screening`.
