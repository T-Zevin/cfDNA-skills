# Cancer-screening routes

## Route selection

| Route | Prefer when | Assay | Core outputs |
|---|---|---|---|
| `screening-fragmentomics-wgs` | broad tumor-naive discovery, paired-end WGS is feasible, reusable genome-wide signals are desired | paired-end low-pass or standard-depth WGS | fragment length, regional fragmentation, selected end patterns, CNV, classifier inputs |
| `screening-targeted-methylation` | tissue localization and targeted epigenetic signal are central, a validated marker panel/assay exists | targeted methylation sequencing | methylation scores, cancer signal, tissue-origin probabilities |
| `screening-multimodal` | a pre-specified validated combination is available and the cohort supports all component assays | fixed multi-analyte design | integrated score plus component-level QC |

## Fragmentomics branch

Confirm paired-end molecule reconstruction, library chemistry, size selection, end repair, trimming, reference build, duplicate policy, depth, GC resources, blacklists, and batch manifest. Treat WPS or nucleotide end motifs as optional subanalyses only when their observability and depth requirements pass separately.

## Targeted methylation branch

Confirm plasma input, conversion or enzymatic chemistry, recovery controls, target panel/version, molecule depth, reference methylomes, marker lock, and classifier revision. Preserve raw and converted-molecule QC.

## Multimodal branch

Require every component to pass its own gate. Fix missing-component handling, normalization, integration model, threshold, and validation cohort before evaluation. Do not assemble an ad hoc multimodal score from individually attractive signals.

## Minimum result set

Report participant flow, preanalytic/batch map, assay QC, locked feature definitions, partition provenance, discrimination with uncertainty, stage/control subgroup results, calibration where relevant, and independent-validation status.
