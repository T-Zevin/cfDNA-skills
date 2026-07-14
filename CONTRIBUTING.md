# Contributing to cfDNA Skills

Thank you for improving a shared, reusable layer for cfDNA research. Contributions may be new literature, evidence records, compatibility rules, deterministic checks, eval cases, documentation, or a derivative skill.

## Before opening a pull request

1. Keep scientific claims traceable to a primary paper, official repository, official documentation, or registered dataset.
2. Record the exact URL and `verified_on` date. Mark uncertainty rather than completing missing facts from memory.
3. Do not commit controlled data, participant identifiers, access tokens, copyrighted supplements, or copied third-party source code.
4. Preserve original software and dataset licenses. An Atlas entry is an index, not relicensing.
5. Add or update an eval case when a contribution changes a scientific decision.
6. Run:

```bash
python scripts/validate_repo.py
python -m unittest discover -s tests -v
```

## Evidence Atlas records

Keep each JSONL record on one line. Prefer stable identifiers and official URLs. Describe exact inputs, assay assumptions, known limitations, and implementation status. A method that exists is not automatically compatible with a proposed dataset.

### Literature suggestions

Propose literature with a DOI or PMID, one primary role, one primary topic, and a one-sentence reuse case. Favor papers that established a signal, introduced a reusable method, independently validated a claim, benchmarked a workflow, or released a resource. Metadata should match PubMed and the publisher record.

After changing `skills/_shared/atlas/literature.jsonl`, rebuild the public exports:

```bash
python scripts/build_literature_outputs.py
```

## Skill changes

Each skill must remain focused on its signature artifact:

- `cfdna-research` decides study and analysis feasibility;
- `cfdna-reproduce` reconstructs and grades reproduction;
- `cfdna-inspect` establishes data readiness.

Cross-cutting scientific rules belong in `skills/_shared`. Deterministic checks belong in scripts; scientific judgment and escalation rules belong in `SKILL.md` or references.

## Derivative works

We welcome forks for specific cancers, assays, languages, institutions, or workflow engines. Please state what changed, retain required Apache-2.0 notices, and preserve attribution for upstream evidence sources.

## Pull request checklist

- [ ] Primary sources and verification dates are present.
- [ ] License and access restrictions are explicit.
- [ ] Unknowns are not silently converted to facts.
- [ ] Tests and repository validation pass.
- [ ] No sensitive or restricted data are included.
