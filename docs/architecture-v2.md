# Architecture v2: from Skill to stable result

cfDNA Skills separates flexible research reasoning from fixed laboratory and computational execution.

```mermaid
flowchart LR
    U["Idea · specimens · FASTQ/BAM · feature table · public data · paper"] --> D["cfDNA Discovery"]
    D --> S["One of 6 domain Skills"]
    D --> R["cfDNA Replay"]
    S --> P["Canonical Route Pack"]
    R --> P
    P --> L1["1. Study design"]
    L1 --> L2["2. Protocol Profile"]
    L2 --> L3["3. Executable workflow"]
    L3 --> O["QC · features · figures · manuscript · provenance"]
    A[("Evidence Atlas")] --> D
    A --> P
    B["cfDNA Bench"] --> D
    B --> P
```

## Public layer: eight Skills

The public interface remains memorable: one discovery entry, one replay engine, and six application domains. A new assay or algorithm normally becomes a route or Route Pack, not a new top-level Skill.

## Scientific layer: 19 canonical routes

Routes define the intended use, cohort, assay, observable signal, prior-information state, evidence query, and responsible domain Skill. They provide comprehensive application coverage without expanding the user's top-level choices.

## Runtime layer: eight workflow archetypes

Multiple routes share technical mechanics. The runtime map groups them into fragmentomics WGS, targeted variants, methylation, mixture fraction, haplotype, CNV/dosage, enrichment sequencing, and multimodal longitudinal analysis. Improvements to one archetype can serve several routes while route-specific designs and protocols remain versioned.

## Implementation unit: Route Pack

Every Route Pack contains:

- `route.json` — machine-readable identity, entry states, maturity, files, stages, outputs, and evidence;
- `design/` — intake schema, study-design profile, and manifest;
- `lab/` — one locked Protocol Profile, reagent table, and sequencing order;
- `workflow/` — executable scripts or workflow engine, pinned environment, test data, and full-run contract;
- `reporting/` — expected QC, figures, reports, manuscript sections, and provenance.

Maturity is reported per layer. The first fragmentomics pack has a locked design and protocol, a CI-tested raw-FASTQ QC stage, and a full Nextflow definition ready for reference-bundle validation.

## Same implementation, multiple users

| User | Entry | System behavior |
|---|---|---|
| Clinician with a cohort idea | `idea` | Interviews, selects route, fixes cohort and sampling design, then issues the Protocol Profile |
| Laboratory with stored material | `specimens` | Audits provenance and selects the compatible protocol branch |
| Bioinformatician with FASTQ | `fastq` | Validates the manifest, runs raw QC, preflights references, and launches the full workflow |
| Analyst with BAM/CRAM | `bam-cram` | Inspects alignment and fragment observability, then enters compatible feature stages |
| Analyst with features | `feature-table` | Reconstructs definitions, audits splits/batches, then runs locked modeling/reporting |
| Researcher without specimens | `public-data` | Selects a compatible public dataset and reuses the same implementation |
| Reproduction study | `paper-replay` | Locks original artifacts and compares intermediate checkpoints before the final result |

## Article path

The repository can support a resource/methods article after three assets mature together:

1. architecture and route coverage;
2. at least one full reference-data checkpoint replay plus a second domain route;
3. paired evaluation showing where Skills and executable Route Packs improve over the same general AI.

The benchmark protocol and correction ledger make improvements measurable, while Route Pack versions keep the evaluated artifact recoverable.
