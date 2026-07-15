---
name: cfdna-transplant
description: Build an end-to-end donor-derived cfDNA research Execution Pack for kidney, heart, lung, or liver transplantation, including longitudinal specimen collection, donor/recipient information, assay selection, sequencing, donor-fraction estimation, biopsy and clinical-event alignment, reference replay, and validation. Use for allograft injury, rejection-monitoring research, post-transplant surveillance, or donor-derived cfDNA data analysis.
---

# cfDNA Transplant

Treat donor-derived cfDNA as an organ- and time-dependent longitudinal signal. Select the organ branch before defining thresholds or endpoints.

Read [evidence-policy.md](../_shared/core/evidence-policy.md), [terminology.md](../_shared/core/terminology.md), [execution-standard.md](../_shared/core/execution-standard.md), [route-pack-standard.md](../_shared/core/route-pack-standard.md), [preanalytic-intake.md](../_shared/core/preanalytic-intake.md), and [routes.md](references/routes.md).

## Build the transplant route

1. Classify Plan, Run, or Replay mode.
2. Record organ, transplant date, donor type, surveillance schedule, biopsy/clinical-event definitions, infection/injury covariates, immunosuppression, and follow-up.
3. Select the kidney, heart, lung, or liver route from [routes.md](references/routes.md).
4. Determine whether donor and recipient genotypes are available and select an established donor-fraction strategy compatible with that information state.
5. Search route and transplant evidence:

```bash
python ../_shared/scripts/query_routes.py --skill cfdna-transplant
python ../_shared/scripts/query_atlas.py literature --topic Transplantation
```

6. Lock collection timing, plasma processing, assay revision, informative-locus logic, background/error model, donor-fraction calculation, and result unit.
7. Align blood draws with biopsy, graft function, infection, treatment, and other injury events without using future information in prediction.
8. Separate within-participant trajectories from cross-sectional comparisons.
9. Deliver the [cfDNA Execution Pack](../_shared/assets/execution-pack-template.md).

## Transplant-specific gates

- Organ and post-transplant time are explicit.
- Donor/recipient relationship and genotype availability match the selected implementation.
- Absolute dd-cfDNA and donor fraction are not treated as interchangeable.
- Rejection reference standard, biopsy timing, infection, and non-rejection injury are represented.
- Organ-specific thresholds are never transferred without validation.

## Handoff

Use `cfdna-replay` for exact reconstruction of a transplant paper or public dataset. Use `cfdna-tissue-origin` when the primary aim is general organ injury rather than donor attribution.
