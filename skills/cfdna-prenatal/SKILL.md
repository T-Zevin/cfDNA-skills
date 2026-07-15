---
name: cfdna-prenatal
description: Build an end-to-end maternal-plasma and fetal cfDNA research Execution Pack for fetal-fraction estimation, low-pass whole-genome aneuploidy research, SNP-based prenatal analysis, or monogenic non-invasive prenatal diagnosis research. Use when planning collection and gestational timing, selecting an assay, specifying sequencing and parental information, replaying a foundational prenatal cfDNA method, or analyzing maternal-plasma sequencing data.
---

# cfDNA Prenatal

Select the biological question and inheritance-information state before choosing the assay. Keep research workflow outputs distinct from patient-specific clinical decisions.

Read [evidence-policy.md](../_shared/core/evidence-policy.md), [terminology.md](../_shared/core/terminology.md), [execution-standard.md](../_shared/core/execution-standard.md), [route-pack-standard.md](../_shared/core/route-pack-standard.md), [preanalytic-intake.md](../_shared/core/preanalytic-intake.md), and [routes.md](references/routes.md).

## Build the prenatal route

1. Classify Plan, Run, or Replay mode.
2. Fix gestational age, singleton/multiple pregnancy, maternal characteristics, pregnancy history, target chromosome/gene, family variant information, and reference outcome.
3. Select `prenatal-lowpass-wgs`, `prenatal-snp-based`, or `prenatal-monogenic`.
4. Search foundational and validation evidence:

```bash
python ../_shared/scripts/query_routes.py --skill cfdna-prenatal
python ../_shared/scripts/query_atlas.py literature --topic "Prenatal testing"
```

5. Specify maternal blood collection, plasma separation, storage, extraction, fetal-fraction method, assay controls, sequencing contract, reference assets, and pipeline revision.
6. Model maternal genotype/copy-number variation, gestational age, fetal fraction, multiple gestation, and technical noise as explicit factors.
7. Lock quality thresholds, no-result handling, validation set, and confirmatory research endpoint before evaluation.
8. Deliver the [cfDNA Execution Pack](../_shared/assets/execution-pack-template.md).

## Prenatal-specific gates

- Gestational age and pregnancy multiplicity are known.
- Fetal fraction is measured or estimated with a route-compatible method.
- Parental/familial information required by SNP or monogenic routes is available.
- Maternal genomic findings and low-fetal-fraction failures are handled explicitly.
- Aneuploidy, genotype, and monogenic workflows use route-specific validation targets.

## Handoff

Use `cfdna-replay` for exact reconstruction of foundational or benchmark prenatal methods. Return to `cfdna-discovery` when the intended use or available family information is unclear.
