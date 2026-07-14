# Design principles

## Decision artifacts

The core product is a Research Passport, Reproducibility Passport, or Data Readiness Certificate. Each artifact organizes evidence, assumptions, methods, requirements, and next actions into a format that can be reviewed, shared, versioned, and connected to downstream workflows.

## Three coordinated layers

1. **Skill layer** — turns an open scientific question into a controlled research workflow.
2. **Evidence layer** — indexes methods, datasets, sources, licenses, and compatibility rules.
3. **Deterministic layer** — performs repeatable checks on manifests, alignment headers, repositories, schemas, and registries.

The three layers combine domain judgment with reproducible inspection.

## Evidence provenance

Every important fact can carry one of four states:

- **Verified** — supported by a primary paper, official repository, official documentation, or inspected artifact;
- **Inferred** — derived transparently from verified information;
- **Assumed** — introduced explicitly to support scenario planning;
- **Unknown** — retained as a visible information request.

This evidence ledger makes results easier to review and update as new information becomes available.

## Compatibility intelligence

Method selection is based on observability and research intent. The compatibility layer connects each analysis to assay chemistry, file type, fragment information, depth, reference assets, metadata, cohort structure, and validation design.

## Graded reproducibility

Reproduction can be evaluated at conceptual, feature, numerical, figure, and claim levels. This creates useful milestones for paper reconstruction and enables cross-implementation comparison with explicit acceptance criteria.

## Research translation

The Passport architecture keeps discovery, validation, clinical context, and intended use connected. It helps teams communicate what a dataset demonstrates, how the result was produced, and what evidence should be collected next.

## Extensibility with provenance

The repository supports disease-, assay-, workflow-, institution-, and language-specific derivatives. Extensions retain source provenance, verification dates, license information, compatibility requirements, schemas, and eval cases so the ecosystem can grow coherently.
