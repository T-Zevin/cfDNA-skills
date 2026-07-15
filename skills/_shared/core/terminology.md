# Controlled terminology

## Entry mode

- `plan`: design the workflow before samples or data exist.
- `run`: specimens or local data already exist.
- `replay`: reconstruct a canonical method on public or local data.

## Route status

- `selected`: best current route for the intended use and available evidence.
- `alternative`: plausible only if a named missing fact changes the decision.
- `excluded`: incompatible with the intended use, prior-information state, assay, or validation design.

## Analysis status

- `supported`: requirements are present and the intended inference is defensible.
- `conditional`: feasible after named checks or under explicit assumptions.
- `exploratory`: appropriate for hypothesis generation.
- `unsupported`: indispensable information or signal observability is absent.

For file readiness use `ready`, `conditional`, `exploratory`, and `not-ready` with the same logic.

## Evidence status

Use `verified`, `inferred`, `assumed`, and `unknown` exactly as defined in `evidence-policy.md`.

## Replay status

- `direct`: original executable implementation and inputs are available.
- `reconstructed`: essential steps can be recovered from source artifacts.
- `partial`: only named checkpoints can currently be reproduced.
- `blocked`: a named indispensable artifact is unavailable.

## Implementation relation

- `original`
- `equivalent`
- `validated-approximation`
- `unvalidated-substitute`

## Readiness gates

- `G0`: intended use and target population are defined.
- `G1`: specimens and pre-analytical metadata are sufficient.
- `G2`: assay and file observability match the route.
- `G3`: controls, cohort structure, and validation are specified.
- `G4`: pipeline, checkpoints, provenance, and deliverables are executable.

## Common assay labels

- `wgs`
- `low-pass-wgs`
- `targeted-sequencing`
- `wgb-seq`
- `reduced-representation-methylation`
- `affinity-methylation`
- `native-long-read`
- `single-stranded-library`
- `double-stranded-library`

Do not map a user term to a controlled label while the assay remains ambiguous.
