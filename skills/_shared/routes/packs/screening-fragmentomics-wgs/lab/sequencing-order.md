# Sequencing order

## Locked replay order

The Cristiano et al. anchor study used paired-end 100-bp Illumina HiSeq sequencing. Use this layout for an exact historical replay when the original material and platform context are available.

## Prospective 5× discovery profile

For a prospective fragmentomics discovery study, lock the following order before library preparation:

- paired-end sequencing;
- read length sufficient to reconstruct both fragment endpoints;
- target mean autosomal coverage, commonly expressed as a study-specific target such as 5×;
- sample-level minimum usable fragments and coverage-uniformity thresholds;
- case/control balance within every flow cell and lane allocation;
- FASTQ delivery with index and run metadata;
- a predeclared resequencing rule based on library and alignment QC.

PE150 can be selected as a current operational layout, but it is a prospective profile rather than the anchor study's PE100 configuration. The analysis retains fragment coordinates after adapter trimming and alignment, so the exact layout is stored in provenance and included in sensitivity analyses when datasets are combined.

## Required delivery sheet

For each library retain sample ID, participant ID, index sequences, plate/well, extraction batch, library batch, sequencing run, lane, read layout, target depth, observed raw bases, FASTQ checksums, and any rerun relationship.
