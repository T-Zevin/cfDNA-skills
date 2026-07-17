# cfDNA Flow: fragmentomics WGS

This Route Pack exposes two execution levels.

## Level 1 — raw FASTQ QC

This dependency-free stage is tested with miniature paired FASTQ files in repository CI. It validates manifest structure, FASTQ syntax, mate counts, base composition, Phred metrics, and per-cycle quality, then writes QC tables, SVG figures, manuscript-ready Methods/Results text, and SHA-256 provenance.

```bash
python skills/_shared/scripts/run_route.py run screening-fragmentomics-wgs \
  --stage raw-qc \
  --manifest /path/sample-manifest.csv \
  --outdir results
```

Use `--max-reads 100000` for a rapid preview or omit it for all reads.

## Level 2 — full fragmentomics workflow

The Nextflow definition fixes the scalable chain:

1. adapter/quality processing with fastp;
2. paired-end alignment with BWA-MEM2 and coordinate-sorted BAM/index generation with samtools;
3. BAM flagstat and depth summaries;
4. fragment-length distribution with FinaleToolkit;
5. DELFI-style regional fragmentation with locked bins, reference, chromosome sizes, and gap definition;
6. four-base end-motif frequencies;
7. optional WPS over a locked BED file;
8. MultiQC aggregation and route-level reporting inputs.

Run the preflight first:

```bash
python skills/_shared/scripts/run_route.py preflight screening-fragmentomics-wgs \
  --stage full \
  --manifest /path/sample-manifest.csv \
  --reference-bundle /path/GRCh38-route-bundle
```

The reference bundle contains the exact locked assets:

```text
GRCh38-route-bundle/
├── GRCh38.fa
├── GRCh38.fa.*                 # BWA-MEM2 index files
├── GRCh38.2bit
├── autosomes.chrom.sizes
├── delfi.100kb.bed
└── wps-regions.bed             # optional
```

Then execute:

```bash
python skills/_shared/scripts/run_route.py run screening-fragmentomics-wgs \
  --stage full \
  --manifest /path/sample-manifest.csv \
  --reference-bundle /path/GRCh38-route-bundle \
  --outdir results
```

## Locked defaults

| Parameter | Default |
|---|---:|
| Alignment MAPQ for DELFI/length | 30 |
| DELFI short fragments | 100–150 bp |
| DELFI long fragments | 151–220 bp |
| DELFI merged window | 5 Mb |
| End-motif length | 4 bases |
| Fragment-length histogram range | observed; one-base bins |
| WPS | off unless `wps-regions.bed` is supplied and enabled |

These defaults are stored with the route version. A paper replay can override them only with the paper-specific values recorded in provenance.

## Full-run acceptance checkpoints

- every manifest sample produces paired trimmed FASTQ, coordinate-sorted BAM, and BAI;
- sample names remain stable across all stages;
- aligned, properly paired, duplicate, depth, and insert-size metrics are retained;
- reference build and contig names match the bins and chromosome-size files;
- every sample produces non-empty fragment-length, DELFI, and end-motif outputs;
- the model stage is not started until feature and batch checks pass.
