# Controlled terminology

## Analysis status

- `supported`: requirements are present and the intended inference is defensible.
- `conditional`: feasible only after named checks or under explicit assumptions.
- `exploratory`: suitable for hypothesis generation, not the intended confirmatory claim.
- `unsupported`: incompatible input, non-identifiable design, or indispensable missing information.

For file readiness use `ready`, `conditional`, `exploratory`, and `not-ready` with the same logic.

## Evidence status

Use `verified`, `inferred`, `assumed`, and `unknown` exactly as defined in `evidence-policy.md`.

## Reproduction status

- `directly-reproducible`
- `reconstructable`
- `partially-reproducible`
- `not-presently-reproducible`

## Implementation relation

- `original`
- `equivalent`
- `validated-approximation`
- `unvalidated-substitute`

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

Do not map a user term to a controlled label when the assay remains ambiguous.
