# Cancer-profiling routes

| Route | Prefer when | Essential inputs | Core outputs |
|---|---|---|---|
| `profiling-targeted-mutation` | specific variant classes or actionable alterations are required | plasma cfDNA, panel design, UMI metadata, matched control/WBC when available | filtered somatic variants, VAF, molecule support, reportable alterations |
| `profiling-cnv-tumor-fraction` | genome-wide burden, CNV, or sample triage is the primary goal | shallow WGS/WES, reference normals, build-specific bins/masks | segmented CNV, tumor-fraction estimate, uncertainty/QC |
| `profiling-methylation-classification` | cancer class, subtype, or tissue origin is the primary output | methylation assay, marker/reference set, locked classifier | class probabilities, tissue-origin scores, assay QC |

## Mutation branch

Specify target territory, variant classes, molecule-depth target, UMI consensus, error model, germline/CH filtering, limit-of-blank/detection, and confirmation rules. Report molecule support separately from raw read depth.

Use the `profiling-targeted-mutation` Route Pack to collect the UMI library contract, paired plasma/WBC metadata, and output requirements. Its current maturity is design `protocol-locked`, lab `specified`, workflow `specified`: raw FASTQ QC is available, but a library-specific consensus/caller implementation must pass its own fixtures and reference checkpoints before a low-frequency variant report is claimed.

## CNV and tumor-fraction branch

Specify genome build, bins, excluded regions, GC/mappability correction, reference panel, segmentation, ploidy, subclonality assumptions, and minimum usable signal. Treat low-signal estimates as interval-censored or below quantifiable range when appropriate.

## Methylation-classification branch

Specify chemistry, conversion/recovery controls, target/reference version, feature definition, normalization, missing-marker handling, model revision, and class universe. Use independent material for validation.
