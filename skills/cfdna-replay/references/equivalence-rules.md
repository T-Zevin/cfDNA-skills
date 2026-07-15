# Implementation equivalence rules

## Compare definitions before code

For fragmentomic features compare:

- physical fragment reconstruction;
- paired, proper-pair, duplicate, secondary, supplementary, and mapping-quality filters;
- TLEN or coordinate convention;
- minimum and maximum fragment length;
- interval overlap policy;
- genome build, masks, and blacklist;
- GC correction and mappability correction;
- bin or window boundaries;
- smoothing and normalization;
- aggregation unit and output scale.

For models compare:

- cohort and sample exclusions;
- participant-level split;
- preprocessing fit scope;
- feature selection scope;
- hyperparameter tuning;
- random seed;
- threshold selection;
- metrics and confidence intervals.

## Labels

- **Original**: the exact code and version used in the publication.
- **Equivalent**: independently shown to implement the same definition and reproduce reference outputs within declared tolerance.
- **Validated approximation**: intentionally differs but has benchmark evidence against the original.
- **Unvalidated substitute**: plausible replacement without equivalence evidence.

Never upgrade a label based only on a shared feature name or visually similar plot.

## Acceptance tests

Prefer fixture-based tests with expected fragment counts, coordinates, feature values, and model partitions. For stochastic workflows define tolerance, seed, and expected variability. Separate numerical reproduction from claim replication.
