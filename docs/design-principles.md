# Design principles

## Decision artifacts, not fluent answers

The product unit is a Research Passport, Reproducibility Passport, or Data Readiness Certificate. Each artifact exposes its evidence, assumptions, exclusions, failure modes, and next decision. A polished paragraph without this audit trail is incomplete.

## Three layers

1. **Skill layer** — converts an open scientific question into a controlled decision process.
2. **Evidence layer** — indexes methods, datasets, sources, licenses, and compatibility rules.
3. **Deterministic layer** — performs reproducible checks on manifests, alignment headers, repositories, schemas, and registries.

The skill may interpret deterministic output; it must not contradict a fatal check without explaining the new evidence.

## Evidence discipline

- Verified information is supported by a primary or official source inspected for the current task.
- Inferred information follows from verified facts but was not reported directly.
- Assumed information is introduced to let a branch proceed and must remain visible.
- Unknown information is decision-relevant and unavailable.

Search results and secondary summaries are discovery aids, not sufficient support for consequential claims.

## Compatibility before popularity

A well-known method can still be unsupported when fragment boundaries, reference resources, assay chemistry, cohort structure, depth, or metadata are incompatible. Method selection starts from observability and intended claim, not citation count.

## Reproduction is graded

Reproduction may be conceptual, feature-level, numerical, figure-level, or claim-level. Matching a figure aesthetically does not establish numerical or implementation equivalence. Missing parameters and hidden reference assets reduce the grade explicitly.

## Clinical restraint

Selected case-control performance does not establish population screening value, clinical utility, regulatory readiness, or patient benefit. The skills keep exploratory research separate from patient-specific decisions.

## Extensibility with provenance

The repository is designed for forks and disease- or assay-specific derivatives. Extensions should retain source provenance, verification dates, license information, compatibility requirements, and failing evals—not only successful examples.
