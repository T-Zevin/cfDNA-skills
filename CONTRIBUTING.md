# Contributing to cfDNA Skills

cfDNA Skills is designed for community reuse. Contributions may add a canonical route, replay checkpoint, literature record, method, dataset, compatibility rule, deterministic check, evaluation case, workflow adapter, translation, or derivative skill.

## Before opening a pull request

1. Connect scientific claims to a primary paper, official repository, official documentation, or registered dataset.
2. Record the exact source URL and `verified_on` date for Atlas additions.
3. Preserve original software and dataset licenses. An index entry does not relicense upstream work.
4. Keep controlled data, participant identifiers, credentials, copyrighted supplements, and copied third-party code out of the repository.
5. Add or update an evaluation case when a contribution changes a routing or scientific decision.
6. Run:

```bash
python scripts/validate_repo.py
python -m unittest discover -s tests -v
```

## Add or improve a Route Pack

A route belongs under one of the six application skills and follows [`route-pack-standard.md`](skills/_shared/core/route-pack-standard.md). A useful contribution specifies:

- intended use and target population;
- specimen, pre-analytical, and assay requirements;
- prior-information state;
- observable signals and analysis family;
- checkpoints from raw input to result;
- control and validation architecture;
- primary literature and compatible public datasets.

For an executable contribution, add a versioned directory under `skills/_shared/routes/packs/<route-id>/`, register it in [`runtime-map.json`](skills/_shared/routes/runtime-map.json), and include the three layers, an output contract, miniature test inputs, and expected outputs. Use [`screening-fragmentomics-wgs`](skills/_shared/routes/packs/screening-fragmentomics-wgs) as the reference layout.

Update [`catalog.json`](skills/_shared/routes/catalog.json), the relevant domain `references/routes.md`, and at least one eval case. Propose a new top-level skill only when the work represents a durable application domain rather than a single assay or algorithm.

## Add a benchmark scenario

Add or improve a record in [`benchmarks/scenarios.jsonl`](benchmarks/scenarios.jsonl), preserve route and entry-state coverage, and run `python skills/_shared/scripts/validate_benchmarks.py`. New executable packs should add an objective execution or reference-concordance endpoint to the paired [benchmark protocol](docs/benchmark-protocol.md).

## Add a replay checkpoint

Replay contributions should identify the source artifact, original implementation when available, required inputs, parameter provenance, expected intermediate output, comparison metric, and acceptance criterion. Favor compact public inputs that can become stable benchmarks.

## Evidence Atlas records

Keep each JSONL record on one line. Prefer stable identifiers and official URLs. Describe exact inputs, assay assumptions, implementation status, and practical reuse value.

After changing `skills/_shared/atlas/literature.jsonl`, rebuild the public exports:

```bash
python scripts/build_literature_outputs.py
```

## Pull request checklist

- [ ] The contribution fits one public skill and, when applicable, one route ID.
- [ ] Primary sources, provenance, and verification dates are present.
- [ ] License and access conditions are recorded.
- [ ] Route, schema, repository, and unit tests pass.
- [ ] No sensitive or restricted data are included.
