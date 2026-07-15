# Pre-analytical intake

Collect only fields that can change route selection or execution.

## Study and participant fields

- intended use, target condition, comparison group, and clinical setting;
- participant count, repeated time points, pairing, and external validation source;
- disease status, stage, treatment, transplant organ, gestational age, or relevant physiological context;
- known tissue, variants, donor/recipient genotypes, or family information when applicable.

## Specimen fields

- biofluid and collection status;
- collection tube/container and manufacturer when known;
- collected volume and derived plasma/serum volume;
- time and temperature from collection to first and second separation;
- centrifugation steps, aliquoting, storage temperature, freeze-thaw count, transport, and hemolysis observations;
- extraction method, input volume, elution volume, yield, fragment profile, and remaining material.

## Assay and data fields

- library/assay chemistry, kit and manual revision;
- single/paired-end, read length, platform, depth, UMI/duplex design, target panel, and indexes;
- FASTQ/BAM/CRAM/fragment/feature files, reference build, preprocessing history, duplicate policy, and trimming;
- sample manifest, participant map, batch/site/operator/run fields, and outcome labels.

## Constraint fields

- budget range, available laboratory platform, turnaround time, compute environment, data-access constraints, and desired final artifact.

Do not ask for every field at once. Start with entry mode, intended use, specimen status, prior information, cohort structure, and budget band; request branch-specific fields after selecting a candidate domain.
