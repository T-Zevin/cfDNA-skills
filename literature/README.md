# cfDNA Literature Atlas

The cfDNA Literature Atlas is a reviewed, searchable map of field-defining studies, reusable methods, independent validations, benchmarks, public resources, guidance, and high-value reviews.

## Choose your format

| Format | Best for |
|---|---|
| [`cfdna-literature-index.md`](cfdna-literature-index.md) | Browsing on GitHub |
| [`cfdna-literature-index.xlsx`](cfdna-literature-index.xlsx) | Filtering, sorting, and research planning |
| [`cfdna-literature-index.tsv`](cfdna-literature-index.tsv) | R, Python, command-line, and database import |
| [`references.bib`](references.bib) | Zotero, EndNote, BibTeX, and manuscript writing |
| [`literature.jsonl`](../skills/_shared/atlas/literature.jsonl) | Agent and application integration |

## What is included

The first release contains 76 peer-reviewed records from 1997–2025 across prenatal testing, transplantation, fragmentomics, WPS and nucleosomes, end motifs, methylation, copy number, mutation and MRD, early detection, monitoring, preanalytics, and reusable software and data resources.

Each record connects the paper to its role, topic, applications, disease context, biospecimen, assay, DOI, PubMed record, and—when available—code, data, and cfDNA Skills method identifiers.

## Curation model

Records are selected for at least one practical role:

- **Landmark** — established a widely used concept, signal, assay, or application;
- **Method** — introduced a reusable analytical or experimental method;
- **Independent validation** — tested performance in an independent, prospective, or clinical cohort;
- **Benchmark** — compared methods, protocols, or robustness;
- **Resource** — released reusable software, a database, an atlas, or a reference;
- **Guideline** — supplied professional practice guidance;
- **Review** — synthesized the field or a major methodological direction;
- **Emerging** — a clearly labeled preprint or recent direction worth tracking before full review.

Metadata are verified against PubMed and DOI records. Selection emphasizes practical influence and reuse value, not journal name alone. See [`schema.md`](schema.md) for the field definitions and contribution rules.

## Search locally

```bash
python skills/_shared/scripts/query_atlas.py literature --text fragmentomics
python skills/_shared/scripts/query_atlas.py literature --topic methylation --role method
python skills/_shared/scripts/query_atlas.py literature --where year=2025 --format json
```

## Contribute

Open a pull request or literature suggestion issue with a DOI or PMID, proposed role, topic, and a one-sentence explanation of why the record belongs in the Atlas. Additions are made in the canonical JSONL registry; the public tables and BibTeX library are generated from it.
