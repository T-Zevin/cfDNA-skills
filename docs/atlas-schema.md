# Evidence Atlas schema and review guide

The Atlas uses line-delimited JSON for literature, method, and dataset records plus a JSON array for compatibility rules. This keeps records diffable, searchable with standard tools, and usable without a database.

## Literature records

Required by validation:

- publication identity: `id`, `title`, `authors`, `year`, `journal`, `pmid`, and `publication_stage`;
- curation fields: `paper_role`, `authority_basis`, and `primary_topic`;
- provenance fields: `paper_url`, `source_urls`, `status`, and `verified_on`.

Recommended fields include DOI and PMCID, topic tags, applications, disease context, biospecimen, assays, linked method IDs, official code, and data accessions. Assign one primary role—Landmark, Method, Independent validation, Benchmark, Resource, Guideline, Review, or Emerging—and use topic tags for cross-cutting relevance. Preprints must be labeled with `publication_stage: Preprint` and normally use the Emerging role. See the full [literature registry schema](../literature/schema.md).

## Dataset records

Required by validation:

- `id`: stable lowercase identifier;
- `title`: study, database, or portal title;
- `status`: `seed`, `reviewed`, or `deprecated`;
- `verified_on`: ISO date of the latest source check;
- `paper_url` and `repository_url`: primary publication and official data location.

Recommended fields include disease, biospecimen, assay, data types, accessions, access class, license or data-use terms, use cases, and limitations. Describe source-study heterogeneity even when a portal has reprocessed data uniformly.

## Method records

Required by validation:

- `id`, `name`, `status`, and `verified_on`;
- `paper_url`;
- at least one valid source URL.

Recommended fields include signal family, inputs, assays, outputs, code and documentation URLs, license, implementation status, explicit requirements, and known risks. A modern implementation should not be labeled equivalent to the original method without a comparison.

## Compatibility rules

Each rule has a stable `id`, affected analyses, required evidence, a testable condition, decisions for missing and violated conditions, and the scientific risk. Rules should express necessary constraints or escalation logic, not merely general advice.

## Review lifecycle

- `seed`: source-checked initial record that has not completed independent community review;
- `reviewed`: scope, sources, license, requirements, and limitations reviewed in a pull request;
- `deprecated`: retained for provenance but no longer recommended as an active record.

A newer `verified_on` date means the linked facts were checked again; it does not by itself change a record to `reviewed`.

## Validation

```bash
python skills/_shared/scripts/validate_atlas.py
python scripts/validate_repo.py
```

Pull requests should rebuild literature exports when the literature registry changes and add an eval when a new record or compatibility rule changes a scientific recommendation.
