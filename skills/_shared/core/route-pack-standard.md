# Canonical Route Pack standard v2

Every public domain skill selects one canonical Route Pack. A Route Pack is a versioned research implementation with three layers whose degrees of freedom decrease from design to execution.

## Layer 1 — Study design

Use agent reasoning within a structured contract. Produce:

- intended use, target population, endpoint, and user entry state;
- case, control, and clinically relevant comparator definitions;
- participant, time-point, discovery, validation, and batch architecture;
- sample and metadata manifest templates;
- assumptions, unresolved decisions, and the evidence needed to resolve them.

Do not let flexibility remove required fields. Persist the design as human-readable Markdown plus machine-readable JSON/TSV/CSV.

## Layer 2 — Wet-lab protocol profile

Select one versioned Protocol Profile rather than composing steps from memory. Lock:

- collection tube/container branch and processing window;
- plasma/serum separation, storage, transport, and aliquoting;
- extraction kit, catalog or protocol identity, input, elution, and QC;
- library/assay kit, protocol revision, input, indexes/UMIs, cycles, and QC;
- sequencing platform class, layout, read length, depth or unique molecules;
- anchor paper, official manual, permitted deviations, and equivalence status.

A local adjustment is a recorded deviation, not a silent replacement. Historical kits remain useful for exact replay; prospective profiles must identify current, source-compatible products separately.

## Layer 3 — Executable analysis

Use deterministic scripts or a workflow engine. Lock:

- input schema and preflight checks;
- tool and container/environment versions;
- reference build, annotations, masks, bins, and checksums;
- commands, filters, parameters, intermediate outputs, and acceptance gates;
- test and test-full data profiles;
- output tables, figures, run manifest, logs, provenance, and manuscript-ready text.

The agent may select a Route Pack and launch it, but must not rewrite the computational definition during a run.

## Route Pack maturity

| Status | Meaning |
|---|---|
| `specified` | Three-layer contract and evidence anchors exist |
| `protocol-locked` | At least one wet-lab Protocol Profile is versioned |
| `executable-smoke` | A deterministic minimal-data run is tested in CI |
| `validated-reference` | Full reference data pass declared numerical checkpoints |

Report maturity at the layer level. A Route Pack can have executable raw-data QC while its full biological feature replay is still awaiting a reference benchmark.

## Required files

```text
<route-id>/
├── route.json
├── design/
│   ├── intake.schema.json
│   ├── study-design.md
│   └── sample-manifest.template.csv
├── lab/
│   ├── protocol-profile.md
│   ├── reagents.tsv
│   └── sequencing-order.md
├── workflow/
│   ├── workflow.md
│   ├── main.nf                  # when a scalable workflow is implemented
│   ├── environment.yml
│   └── bin/
├── reporting/
│   └── output-contract.md
└── test/
    ├── manifest.csv
    ├── minimal inputs
    └── expected.json
```

## Standard output contract

Each executable run creates:

```text
results/
├── qc/                 # TSV and JSON metrics
├── figures/            # SVG/PDF/PNG figures
├── reports/            # GitHub-readable Markdown reports
├── manuscript/         # Methods, Results, and figure legends from run facts
└── provenance/         # input hashes, versions, parameters, and commands
```

## Replay and public-data requirement

Use the same computational implementation for prospective samples, local FASTQ/BAM, and compatible public data. A public-data branch must retain the original specimen and library provenance and declare any mismatch with the selected Protocol Profile.
