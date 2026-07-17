# Output contract

Every run writes a self-contained `results/` directory with machine-readable metrics, publication-ready vector figures, Markdown reports, manuscript text derived from run facts, and input provenance.

| Output | Contract |
|---|---|
| `qc/fastq_qc.tsv` | One row per sample and read mate with counts, lengths, base composition, and Phred metrics |
| `qc/fastq_qc.json` | The same metrics plus per-cycle quality arrays |
| `figures/per-cycle-mean-quality.svg` | Vector line plot with each sample/mate represented |
| `figures/read-summary.svg` | Vector read-count summary by sample |
| `reports/QC-report.md` | Human-readable gate table and file inventory |
| `manuscript/Methods.md` | Methods wording populated from the manifest and executed parameters |
| `manuscript/Results.md` | Results wording populated from computed metrics |
| `provenance/run-manifest.json` | Route version, parameters, relative input names, and SHA-256 checksums |

The raw-QC smoke workflow guarantees these outputs. The full workflow extends the same directory with alignment QC, fragment-length, DELFI-style regional fragmentation, end-motif, optional WPS, model, and figure checkpoints.
