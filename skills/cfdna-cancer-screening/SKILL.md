---
name: cfdna-cancer-screening
description: Build an end-to-end cfDNA cancer-screening or early-detection Execution Pack covering specimen collection, preanalytics, assay choice, sequencing, canonical pipelines, validation, and reference replay. Use for cancer-versus-control discovery, multi-cancer early detection, cancer signal origin, pulmonary nodule or other malignancy triage, and tumor-naive cohorts where no patient-specific variant is known; supports fragmentomics WGS, targeted methylation, and predeclared multimodal routes.
---

# cfDNA Cancer Screening

Select and specify one canonical route for tumor-naive cancer detection. Do not combine assay branches until one primary route has a complete validation plan.

Read [evidence-policy.md](../_shared/core/evidence-policy.md), [terminology.md](../_shared/core/terminology.md), [execution-standard.md](../_shared/core/execution-standard.md), [route-pack-standard.md](../_shared/core/route-pack-standard.md), [preanalytic-intake.md](../_shared/core/preanalytic-intake.md), and [routes.md](references/routes.md).

## Build the screening route

1. Classify the request as Plan, Run, or Replay.
2. Fix the population, target cancer(s), control spectrum, clinical setting, stage distribution, endpoint, and intended use.
3. Audit whether collection site, processing, extraction, library, sequencing run, and outcome overlap across groups.
4. Select one route: `screening-fragmentomics-wgs`, `screening-targeted-methylation`, or `screening-multimodal`.
5. Query landmark, method, independent-validation, benchmark, and resource records:

```bash
python ../_shared/scripts/query_routes.py --skill cfdna-cancer-screening
python ../_shared/scripts/query_atlas.py literature --topic "Early and multi-cancer detection"
python ../_shared/scripts/query_atlas.py datasets --disease cancer
```

6. For Plan mode, specify collection, processing, extraction, assay, sequencing order, batch allocation, and locked analysis plan.
7. For Run mode, establish file and metadata readiness before feature extraction.
8. For Replay mode, use `cfdna-replay` with an anchor paper, public dataset, and intermediate checkpoints.
9. Build discovery, internal validation, and independent validation as separate partitions. Keep all participant-linked samples within one partition and fit learned preprocessing only on training data.
10. Deliver the [cfDNA Execution Pack](../_shared/assets/execution-pack-template.md).

## Screening-specific gates

- Controls must represent the intended clinical comparison, not only conveniently selected healthy participants.
- Collection and processing batches must overlap biological groups.
- The route must declare whether cancer signal origin is part of the endpoint.
- Assay and model thresholds must be fixed before independent validation.
- Population-screening language requires an appropriate target population and prospective validation architecture.

## Handoff

Route known cancer with molecular characterization aims to `cfdna-cancer-profiling`. Route serial MRD or treatment-response aims to `cfdna-cancer-monitoring`.
