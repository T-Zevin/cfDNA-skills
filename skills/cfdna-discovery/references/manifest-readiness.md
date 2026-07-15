# Sample-manifest readiness

## Minimum identity and design fields

- unique sample identifier;
- unique participant identifier;
- outcome/group and sampling time;
- file path and file type;
- cohort role or data split;
- recruitment site and technical batch.

## Minimum biospecimen fields

- biofluid and anatomical source;
- plasma versus serum;
- collection tube or anticoagulant;
- time to first processing;
- centrifugation when available;
- storage and freeze-thaw;
- extraction input and method.

## Minimum assay fields

- library preparation and size selection;
- amplification and molecular identifiers;
- assay and platform;
- read layout and length;
- depth or coverage definition;
- reference build;
- alignment and duplicate policy.

## Participant and batch checks

- keep all samples from one participant in one data partition;
- identify repeated and longitudinal samples;
- check whether each technical batch contains multiple outcome groups;
- check whether site, tube, extraction, library, run, or period acts as an outcome proxy;
- compare age, sex, stage, and clinically relevant covariates by group;
- document missingness by group rather than only overall.

## Interpretation

A rule-based manifest audit identifies risks; it does not prove the absence of unrecorded confounding or establish biological validity.
