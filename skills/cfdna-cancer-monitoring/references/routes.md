# Cancer-monitoring routes

| Route | Prefer when | Essential inputs | Core outputs |
|---|---|---|---|
| `monitoring-tumor-informed-mrd` | tumor tissue or validated patient-specific variants are available | tumor variants, serial plasma, molecule-aware assay | per-variant evidence, sample MRD call, longitudinal status |
| `monitoring-tumor-naive-panel` | tissue is unavailable and a fixed panel has validated coverage | serial plasma, fixed panel, WBC/control strategy | somatic calls, VAF trajectory, sample/participant status |
| `monitoring-longitudinal-burden` | the primary signal is tumor fraction, CNV, methylation, or fragmentomics | serial assay-consistent samples and locked burden metric | burden trajectory, change from baseline, progression/response association |

## Tumor-informed branch

Freeze variant selection, assay design, molecule threshold, sample positivity rule, failed-target handling, and redraw policy. Keep assay-design failure separate from biological negativity.

## Tumor-naive branch

Freeze panel, error model, WBC/CH filtering, germline handling, reportable territory, and multi-variant rule. Validate longitudinal specificity in non-recurrence controls.

## Longitudinal-burden branch

Use one assay and feature definition across time points or document bridging validation. Predefine baseline, percent/absolute change, below-quantification handling, and time-varying clinical covariates.
