# Genome-wide fragmentomics screening route

**cfDNA Skills · cfDNA EXECUTION PACK**

*A specimen-to-result execution plan for a 5× plasma WGS cohort*

> **Decision:** EXECUTE — route screening-fragmentomics-wgs with locked checkpoints

The workflow turns paired-end plasma WGS into fragment length, regional fragmentation, end-pattern, and CNV features, then evaluates them through participant-level, batch-aware model development and a reserved confirmation set.

## Artifact

| Field | Value |
| --- | --- |
| Artifact type | cfDNA EXECUTION PACK |
| Route ID | screening-fragmentomics-wgs |

## Snapshot

| Item | Value |
| --- | --- |
| Mode | Run |
| Primary assay | Paired-end WGS |
| Primary signal | Fragmentomics |
| Validation | Participant-level |

## 1. Specimen and assay contract

| Stage | Locked Field |
| --- | --- |
| Blood collection | tube, draw-to-spin, centrifugation, storage |
| Library | chemistry, input mass, size selection, PCR cycles |
| Sequencing | paired-end layout, read length, target depth, lane and batch |
| Provenance | participant, specimen, extraction, library, run, clinical labels |

## 2. Pipeline checkpoints

| Checkpoint | Output | Acceptance |
| --- | --- | --- |
| C1 | sample and file inventory | one-to-one identities and checksums |
| C2 | fragment table | locked pairing, MAPQ, duplicate, contig, and length filters |
| C3 | QC ledger | depth, insert size, GC, duplication, contamination, batch reviewed |
| C4 | feature matrices | sample rows and training-only transformations |
| C5 | model predictions | participant-independent predictions with frozen preprocessing |
| C6 | confirmation report | predeclared metrics, confidence intervals, subgroup and batch views |

## 3. Feature program

| Priority | Family | Purpose |
| --- | --- | --- |
| Core | fragment length and regional fragmentation | primary tumor-naive signal |
| Orthogonal | end patterns | independent feature family after end observability check |
| Comparator | CNV and tumor fraction | separate tumor burden from fragmentation signal |
| Biological | WPS/TSS aggregation | tissue and chromatin interpretation |

## 4. Validation and deliverables

Lock participant-level partitions before feature selection; retain outcome overlap across technical batches; fit normalization, selection, and models inside training data; export the manifest audit, fragment contract, QC ledger, feature dictionary, frozen environment, predictions, performance table, calibration, subgroup views, and full provenance record.

---

*Structured by cfDNA Skills · routes, evidence, checkpoints, and provenance in one research artifact.*
