# Workflow contract: UMI-aware targeted mutation profiling

The Route Pack has a tested raw-FASTQ QC entry stage. The consensus and variant-calling implementation remains **specified**, because it must be selected only after the library-specific UMI structure and validated assay controls are available.

## Canonical computational chain

1. Validate the manifest, FASTQ syntax, mate names, metadata, panel/references, and UMI structure.
2. Extract UMI before any trimming step that could remove UMI bases; store the original UMI in `RX` and molecule identity in `MI`.
3. Trim adapters, align to the locked reference, add read groups, and retain alignment and target-coverage metrics.
4. Group reads into molecular families using UMI, mapped coordinates, orientation, and the documented edit-distance rule.
5. Build single-strand consensus, then duplex consensus only when both strands and the library design support it. Report raw-read, UMI-family, consensus, and duplex depth separately.
6. Call SNV/indel with a versioned caller, panel of normals, background-error model, and explicit molecule-support thresholds.
7. Apply germline and CHIP/WBC handling without silently deleting discordant plasma/WBC calls; retain the attribution rationale.
8. Annotate the filtered call set with locked transcript, knowledgebase, and reference versions; generate a traceable research report.

## Required non-negotiable inputs

- Panel BED and reportable-region BED matched to the reference build.
- Library read structure and UMI extraction rule.
- UMI/duplex consensus settings and expected molecule-depth target.
- Panel of normals or an explicit reason it is unavailable.
- Buffy-coat/WBC decision policy and its limitations.
- Positive-control and limit-of-detection plan.

Do not label a full caller implementation as equivalent to this Route Pack until it passes its own fixture, truth-set, and reference-data checkpoints.
