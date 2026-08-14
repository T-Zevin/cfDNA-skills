# Output contract: UMI-aware targeted cfDNA mutation profiling

The tested raw-QC entry stage guarantees `qc/fastq_qc.tsv`, `qc/fastq_qc.json`, quality figures, a Markdown QC report, manuscript-ready QC text, and an input-hash manifest.

Before the full route can be called validated, its selected implementation must additionally write:

| Output | Minimum content |
|---|---|
| `qc/molecule_qc.tsv` | raw reads, on-target reads, unique molecules, UMI-family sizes, consensus and duplex yield, coverage and callable territory |
| `variants/raw.vcf.gz` | caller and filter provenance before biological attribution |
| `variants/filtered.vcf.gz` | all filter decisions, molecule/duplex support, and PoN/WBC status retained |
| `variants/annotated.tsv` | genome build, panel/revision, transcript and annotation versions, evidence and reportability fields |
| `reports/targeted-variant-report.md` | QC gates, detection-limit context, variant-attribution rationale, caveats, and research-only status |
| `provenance/run-manifest.json` | source hashes, reference/panel/PoN versions, command lines, container digests, and workflow revision |

Raw read depth must never substitute for independent molecule depth in a low-frequency-variant claim.
