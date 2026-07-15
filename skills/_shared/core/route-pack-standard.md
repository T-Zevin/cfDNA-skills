# Canonical Route Pack standard

Every domain skill must deliver one primary **cfDNA Execution Pack**. Use the shared template in `../assets/execution-pack-template.md`.

## Required components

1. **Route identity** — route ID, domain skill, mode, intended use, reference evidence, and version.
2. **Entry conditions** — specimens, cohorts, prior information, files, metadata, budget, and timeline.
3. **Collection plan** — biofluid, tube or container class, processing window, separation, storage, transport, aliquoting, and tracked variables.
4. **Wet-lab protocol map** — extraction, input, library/assay, controls, kit manufacturer/catalog number, manual revision, reported deviations, and QC.
5. **Sequencing order** — platform class, layout, read length, depth/unique molecules, indexing/UMI needs, requested files, and demultiplexing rules.
6. **Pipeline lock** — implementation, revision, environment/container, reference build, annotations, filters, parameters, intermediate outputs, and commands or workflow entry point.
7. **Acceptance ladder** — G0–G6 tests, expected ranges or reference outputs, decision owner, and corrective action.
8. **Output contract** — tables, figures, machine-readable manifests, provenance, and comparison target.
9. **Failure localization** — the earliest failed gate, evidence, consequence, and exact recovery test.

## Route variants

Keep variants inside one domain skill when they share an intended use and differ only by an established assay branch. Create a new public skill only when the user population, longitudinal design, or decision target changes materially.

## Replay requirement

Whenever suitable public data exist, provide a Replay branch containing a pinned dataset, reproducible environment, intermediate checkpoints, and final comparison. A route without a completed Replay branch may be offered for planning but must not be described as a validated reference implementation.
