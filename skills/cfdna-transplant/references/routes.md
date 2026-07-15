# Transplant routes

| Route | Primary context | Required timeline | Key covariates |
|---|---|---|---|
| `transplant-kidney-ddcfdna` | kidney allograft injury and rejection | transplant, draw, biopsy, treatment | renal function, infection, donor type, biopsy phenotype |
| `transplant-heart-ddcfdna` | cardiac allograft injury and rejection | transplant, surveillance draw, biopsy | graft function, rejection grade, infection, intervention |
| `transplant-lung-ddcfdna` | lung allograft injury and rejection | transplant, draw, bronchoscopy/biopsy | infection, lung function, rejection phenotype |
| `transplant-liver-ddcfdna` | liver allograft injury and rejection | transplant, draw, biopsy/clinical event | liver tests, infection, graft injury, intervention |

## Shared assay decisions

Document whether the method is genotype-dependent or genotype-independent; informative SNP selection; donor/recipient genotype quality; sequencing or targeted assay depth; contamination and chimerism handling; donor-fraction denominator; absolute concentration inputs; and lower quantifiable range.

## Longitudinal output

Produce per-draw dd-cfDNA, assay QC, time since transplant, matched event/biopsy window, graft-function variables, infection/non-rejection injury flags, and a participant-level trajectory. Use organ-specific evidence for thresholds and performance estimates.
