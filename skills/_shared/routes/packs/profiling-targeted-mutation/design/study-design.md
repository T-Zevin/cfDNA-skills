# Study-design contract: UMI-aware targeted cfDNA mutation profiling

## Lock before sequencing

- State one primary purpose: molecular profiling, therapy-selection research, tumor-naive monitoring research, or MRD research.
- Fix the reportable genomic territory, variant classes, reference build, panel revision, and variant annotation release.
- Record the UMI source, read structure, UMI length, single- or duplex-UMI design, and the intended consensus rule.
- Define the required unique-molecule depth, positive and negative controls, panel of normals, and limit-of-blank/limit-of-detection study.
- For somatic attribution, collect matched buffy-coat/WBC material whenever compatible with the study design and specify the CHIP/germline decision policy.

## Cohort and batch rules

- Keep all longitudinal samples from one participant in the same development/validation partition.
- Mix cases, controls, plasma, WBC, positive controls, and negative controls across library and sequencing batches.
- Preserve collection, processing, storage, extraction, library, lane, and assay-revision metadata.
- Do not report a clinical decision from this research Route Pack without an assay-specific analytical and clinical validation program.

## Acceptance gates

| Gate | Required evidence |
|---|---|
| G1 specimen | Plasma provenance, input amount, collection/processing times, and matched-control relationship |
| G2 assay | Panel, UMI structure, controls, library revision, and sequencing contract |
| G3 sequencing | Paired FASTQ integrity, read layout, indexes, and required molecular depth |
| G4 molecules | UMI extraction, family-size distribution, consensus yield, on-target fraction, and duplicate policy |
| G5 variants | Background error model, PoN, WBC/CHIP policy, independent molecule support, and filter trace |
| G6 report | Annotation version, evidence level, reportability rules, and orthogonal-confirmation policy |
