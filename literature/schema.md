# Literature registry schema

The canonical registry is [`skills/_shared/atlas/literature.jsonl`](../skills/_shared/atlas/literature.jsonl). Each line is one JSON object.

## Core identity

| Field | Type | Meaning |
|---|---|---|
| `id` | string | Stable identifier in the form `lit-pmid-<PMID>` |
| `title` | string | Publication title from PubMed |
| `authors_short` | string | Compact display citation |
| `authors` | array | PubMed author list |
| `year` | integer | Publication year |
| `journal` | string | Journal title |
| `doi`, `pmid`, `pmcid` | string | Persistent publication identifiers |
| `publication_stage` | string | `Peer-reviewed` or `Preprint` |

## Curation and scientific routing

| Field | Type | Meaning |
|---|---|---|
| `paper_role` | string | `Landmark`, `Method`, `Independent validation`, `Benchmark`, `Resource`, `Guideline`, `Review`, or `Emerging` |
| `authority_basis` | string | Why the record is included in the curated core |
| `primary_topic` | string | Main search and display category |
| `topic_tags` | array | Additional topic memberships |
| `applications` | array | Intended research or clinical-research uses |
| `disease_context` | array | Disease, population, or physiological context |
| `biospecimen` | string | Primary cfDNA biospecimen |
| `assays` | array | Experimental or sequencing modalities |
| `method_ids` | array | Links to method records in the Evidence Atlas |

## Provenance and reuse

| Field | Type | Meaning |
|---|---|---|
| `code_url` | URL | Official implementation when available |
| `data_accession` | string | Public or controlled-access identifier |
| `data_url` | URL | Official data or resource location |
| `paper_url` | URL | Preferred DOI or publication link |
| `source_urls` | array | Sources used to verify or connect the record |
| `status` | string | `seed`, `reviewed`, or `deprecated` |
| `verified_on` | date | Last metadata review in `YYYY-MM-DD` format |

## Adding a record

1. Verify the title, authors, journal, year, DOI, PMID, and PMCID against PubMed or the publisher.
2. Assign one primary role and one primary topic; use tags for cross-cutting relevance.
3. Link official code, repository, and accession pages when they exist.
4. Add the record to the canonical JSONL file.
5. Run `python scripts/build_literature_outputs.py` and the repository validation suite.
