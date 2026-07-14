# Alignment and fragment readiness

## FASTQ

Inspect or request read layout, mate consistency, read length, platform, adapter and UMI structure, lane/run, quality, duplication indicators, library type, size selection, intended reference, and aligner.

## BAM/CRAM

Inspect:

- quick integrity check and index;
- coordinate sort order;
- reference sequences and lengths;
- read groups and sample identifiers;
- paired, proper-pair, unmapped, secondary, supplementary, duplicate, and QC-fail flags;
- mapping-quality distribution;
- TLEN and reconstructed fragment-length behavior;
- soft clipping and overlapping pairs;
- depth/coverage definition;
- CRAM reference availability;
- availability of original FASTQ and alignment parameters.

## Signal-specific questions

### Fragment length and regional fragmentation

Require trustworthy fragment reconstruction, consistent paired-end handling, duplicate rules, mapping filters, genome build, and correction resources.

### End motifs and cleavage

Confirm observed physical ends, strand/orientation convention, reference sequence, k-mer definition, soft-clipping policy, overlapping-pair behavior, and library effects on ends.

### WPS and nucleosome profiles

Confirm exact WPS definition, fragment-length filters, window, smoothing, reference map or sites, depth, and aggregation plan.

### CNV and tumor fraction

Confirm coverage uniformity, binning, genome build, GC/mappability resources, reference normals, sex chromosomes, ploidy assumptions, and lower-signal limitations.

### Mutation and MRD

Confirm panel/target design, UMI and duplex behavior, background-error model, matched leukocytes, clonal hematopoiesis control, limits of blank/detection, and participant-level calling rule.

### Methylation

Identify bisulfite, enzymatic, affinity-enrichment, targeted, or native-read assay. Confirm conversion/enrichment QC, CpG coverage, reference atlas, batch compatibility, and output definition.
