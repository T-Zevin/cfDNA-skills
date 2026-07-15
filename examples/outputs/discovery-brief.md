# 50 HCC cases + 50 healthy controls · 5× WGS

**cfDNA Skills · DISCOVERY BRIEF**

*From an initial cohort description to one routed cfDNA study*

> **Decision:** SELECTED — screening-fragmentomics-wgs

The strongest first route is a tumor-naive, genome-wide fragmentomics discovery study using paired-end plasma WGS. The immediate objective is to establish a reproducible feature and validation workflow before expanding the clinical claim or adding modalities.

## Artifact

| Field | Value |
| --- | --- |
| Artifact type | DISCOVERY BRIEF |
| Route ID | screening-fragmentomics-wgs |
| Handoff skill | cfdna-cancer-screening |

## Snapshot

| Item | Value |
| --- | --- |
| Entry mode | Run |
| Cohort | 50 HCC / 50 healthy |
| Assay | 5× paired-end WGS |
| Route | Fragmentomics |

## 1. Routing evidence

| Fact | Status | Effect |
| --- | --- | --- |
| Case-control HCC cohort | Verified | Routes to cancer screening discovery |
| 5× paired-end plasma WGS | Verified | Supports genome-wide fragment features |
| Tumor tissue or patient-specific variants | Not required | Favors tumor-naive route |
| Tube, processing, library, batch, stage | Requested | Completes readiness gates G1–G3 |

## 2. Route decision

| Route | Status | Reason |
| --- | --- | --- |
| screening-fragmentomics-wgs | Selected | Direct match to assay and discovery objective |
| profiling-cnv-tumor-fraction | Comparator | Useful orthogonal WGS signal |
| monitoring-tumor-informed-mrd | Excluded | No longitudinal design or personalized variant set |

## 3. Readiness snapshot

| Gate | Status | Next |
| --- | --- | --- |
| G0 Intended use | Ready | Lock discovery endpoint |
| G1 Specimen provenance | Conditional | Add collection and processing metadata |
| G2 Signal observability | Conditional | Confirm library, trimming, duplicate policy |
| G3 Validation | Conditional | Lock participant split and batch overlap |
| G4 Execution | Next | Build the domain Execution Pack |

## 4. Exact handoff

Use $cfdna-cancer-screening with route screening-fragmentomics-wgs. Build a cfDNA Execution Pack for 50 HCC cases, 50 healthy controls, and 5× paired-end plasma WGS; include pre-analytical fields, fragment construction, QC, feature families, leakage-safe modeling, orthogonal CNV/tumor-fraction comparison, checkpoints, and validation deliverables.

---

*Structured by cfDNA Skills · routes, evidence, checkpoints, and provenance in one research artifact.*
