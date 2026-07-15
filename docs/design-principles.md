# Design principles

## One front door

`cfdna-discovery` is the default public entry point. It converts an incomplete research idea, specimen collection, data folder, or paper into one selected route and one explicit handoff. Specialist skills remain directly callable for experienced users.

## Application-first domains

The public skills follow the decisions researchers actually make: cancer screening, cancer profiling, cancer monitoring, transplantation, prenatal research, tissue origin, and reproduction. Techniques such as fragmentomics, methylation, mutation, CNV, WPS, and tissue deconvolution are route components rather than disconnected top-level products.

## Routes carry the detail

A small public interface sits above a versioned catalog of canonical routes. Each route defines its intended use, applicable specimens, assay, required prior information, measurable signals, analysis family, validation pattern, and literature query. Route packs can grow without forcing users to choose among dozens of skills.

## Three entry modes

Every domain skill accepts the same three starting states:

1. **Plan** — no samples or data yet;
2. **Run** — specimens or local data already exist;
3. **Replay** — reproduce a canonical method on public or local data.

This shared operating model keeps laboratory planning and bioinformatics connected.

## Three decision artifacts

- A **Discovery Brief** records the selected route, decisive facts, readiness gates, and handoff.
- A **cfDNA Execution Pack** specifies the specimen-to-result workflow, checkpoints, validation, and deliverables.
- A **Replay Report** records the source reconstruction, executable checkpoints, equivalence assessment, and results.

These artifacts can be reviewed, shared, versioned, rendered, and connected to downstream workflows.

## Three coordinated layers

1. **Skill layer** — interviews, routes, plans, and evaluates the research workflow.
2. **Evidence layer** — indexes methods, datasets, literature, licenses, and compatibility rules.
3. **Deterministic layer** — performs repeatable checks on manifests, alignments, repositories, schemas, routes, and registries.

## Evidence provenance

Important facts can carry one of four states: **verified**, **inferred**, **assumed**, or **unknown**. This ledger makes a route easier to review and update when new materials arrive.

## Compatibility before popularity

Method selection follows intended use and signal observability. The system connects each route to assay chemistry, file type, fragment information, depth, reference assets, metadata, cohort structure, and validation design.

## Reproduction by checkpoints

Reproduction is evaluated at conceptual, feature, numerical, figure, and claim levels. Stable intermediate checkpoints make paper reconstruction and cross-implementation comparisons reviewable.

## Extensibility with provenance

Contributors can add route packs, evidence records, replay checkpoints, benchmarks, adapters, translations, or derivative skills. Extensions retain source provenance, verification dates, licenses, schemas, and eval cases so the ecosystem can grow coherently.
