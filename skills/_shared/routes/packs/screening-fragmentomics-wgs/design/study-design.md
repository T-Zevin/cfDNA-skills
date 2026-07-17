# Study-design profile: genome-wide fragmentomics screening

## Best-fit questions

Use this route for paired-end plasma cfDNA WGS studies in which regional fragmentation, fragment length, end patterns, copy-number-related signal, or nucleosome footprints are the primary observables. The anchor use case is a case-control discovery study such as 50 hepatocellular-carcinoma cases and 50 controls at approximately 5× WGS.

## Design interview

The Skill must resolve the following decisions before ordering an assay:

1. Intended use: biomarker discovery, symptomatic triage, nodule classification, or an early-detection validation study.
2. Target population: recruitment setting, age range, comorbidities, cancer spectrum, and stage distribution.
3. Comparison groups: cases, healthy controls, and clinically relevant benign or inflammatory controls.
4. Sampling time: before treatment when the aim is untreated disease detection; otherwise record treatment and timing explicitly.
5. Participant structure: one participant ID across aliquots, repeat draws, sequencing reruns, and longitudinal visits.
6. Batch architecture: collection site, tube, processing delay, extraction batch, library batch, flow cell, and sequencing run.
7. Validation architecture: discovery, locked internal validation, and independent validation are separate partitions.

## Stable default for a 50-case/50-control discovery cohort

- Treat the study as method development, not a final population-performance estimate.
- Include clinically relevant controls when the intended comparison is not cancer versus healthy volunteers.
- Randomize or balance biological groups across extraction, library, and sequencing batches.
- Keep all material from one participant in the same model partition.
- Preserve a locked holdout if the sample size allows it; otherwise use participant-level nested resampling and plan a later independent cohort.
- Predeclare the primary feature family and metric. Use secondary feature families as secondary analyses.
- Record stage, tumor burden, hemolysis, plasma volume, cfDNA input, and library yield because they help distinguish biology from sample quality.

## Entry-state handoffs

| Starting point | First action | Stable handoff |
|---|---|---|
| Idea only | Complete the intake and cohort/batch plan | Protocol Profile |
| Stored whole blood or plasma | Audit collection, processing delay, storage, and volume | Compatible protocol branch or documented deviation |
| Extracted cfDNA | Audit extraction, input, fragment profile, and remaining volume | Library and sequencing order |
| FASTQ | Validate the manifest and run raw FASTQ QC | Full workflow preflight |
| BAM/CRAM | Inspect build, sort/index, pairing, read groups, duplicates, and fragment observability | Feature stages |
| Feature table | Reconstruct feature definitions and sample splits | Modeling/reporting stage |
| Public data | Verify access, assay, build, and cohort compatibility | Replay with the same workflow |
| Paper | Lock paper, supplement, code revision, and checkpoints | `cfdna-replay` plus this Route Pack |

## Minimum model contract

The analysis must keep preprocessing and model fitting inside training partitions, report participant-level splits, include a batch-sensitivity analysis, and retain a simple locked baseline model alongside any advanced model. The primary manuscript result should connect a declared clinical comparison to a declared validation partition and output metric.
