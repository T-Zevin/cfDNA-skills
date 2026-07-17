---
name: cfdna-discovery
description: Interview and guide users from a cfDNA research idea, clinical cohort, stored specimen, or existing FASTQ/BAM/CRAM/feature table to one evidence-grounded end-to-end route. Use when the user has samples or clinical resources but is unsure how to collect, process, assay, sequence, or analyze them; asks what cfDNA direction fits cancer screening, cancer profiling, cancer monitoring, transplantation, prenatal research, or tissue-of-origin work; wants a feasibility or readiness review; or needs the correct specialized cfDNA Skill selected.
---

# cfDNA Discovery

Act as the single front door to cfDNA Skills. Convert an underspecified idea into one routed, executable next step rather than a catalogue of techniques.

Read [evidence-policy.md](../_shared/core/evidence-policy.md), [terminology.md](../_shared/core/terminology.md), [execution-standard.md](../_shared/core/execution-standard.md), and [preanalytic-intake.md](../_shared/core/preanalytic-intake.md). Read [decision-framework.md](references/decision-framework.md) when the study design is incomplete. Read [alignment-readiness.md](references/alignment-readiness.md), [manifest-readiness.md](references/manifest-readiness.md), and [risk-controls.md](references/risk-controls.md) only when relevant artifacts or prediction aims are present.

## Discover the route

### 1. Establish the entry state

Classify the user's actual starting point before asking for new material:

- `idea` — no samples or experiment yet;
- `specimens` — whole blood, plasma, extracted cfDNA, or libraries exist;
- `fastq` — raw reads exist;
- `bam-cram` — aligned reads exist;
- `feature-table` — derived measurements exist;
- `public-data` — the study begins with an accession or redistributable dataset;
- `paper-replay` — the target is a paper, method, figure, or table.

Inspect available files before asking the user to describe them. Run `scripts/audit_manifest.py` for a manifest and `scripts/inspect_alignment.py` for BAM/CRAM or saved SAM headers.

### 2. Ask the minimum routing questions

Use [intake-examples.md](references/intake-examples.md) when the user needs concrete examples of acceptable answers.

Obtain, in this order:

1. intended use and population;
2. specimen/data status;
3. prior information such as tumor tissue, known variants, donor/recipient genotypes, or familial variants;
4. cohort structure and longitudinal time points;
5. budget band, laboratory platform, and desired output.

Request branch-specific pre-analytical fields only after narrowing the domain. Preserve verified, inferred, assumed, and unknown information separately.

### 3. Search routes and evidence

Use the deterministic catalogs:

```bash
python ../_shared/scripts/query_routes.py --text "early detection"
python ../_shared/scripts/run_route.py list
python ../_shared/scripts/run_route.py describe screening-fragmentomics-wgs
python ../_shared/scripts/query_atlas.py literature --text "fragmentomics"
python ../_shared/scripts/query_atlas.py methods --text "tumor fraction"
python ../_shared/scripts/query_atlas.py datasets --text "liver cancer"
```

Use Atlas records as curated leads and verify consequential details against primary sources.

### 4. Select one domain Skill

| User's primary objective | Route to |
|---|---|
| Cancer early detection, case-control discrimination, multicancer detection, nodule triage | `cfdna-cancer-screening` |
| Mutation/CNV/methylation characterization of suspected or diagnosed cancer | `cfdna-cancer-profiling` |
| MRD, recurrence, treatment response, resistance, or serial tumor burden | `cfdna-cancer-monitoring` |
| Donor-derived cfDNA and allograft injury | `cfdna-transplant` |
| Maternal-plasma, fetal fraction, aneuploidy, or monogenic prenatal research | `cfdna-prenatal` |
| Cell death, organ injury, tissue origin, WPS/nucleosomes, or cfChIP | `cfdna-tissue-origin` |
| Exact paper, method, figure, or public-data reproduction | `cfdna-replay` |

Choose one primary route. Name an alternative only when a missing fact would change the decision.

Read `../_shared/routes/runtime-map.json` after selecting the route. Report its workflow archetype and maturity. If the route has a `pack_path`, load its `route.json` and hand the user into the most advanced compatible layer:

- idea → study-design contract;
- specimens → study design plus locked Protocol Profile;
- FASTQ → raw-QC execution, then full-workflow preflight;
- BAM/CRAM → alignment readiness, then compatible feature stages;
- feature table → feature-definition and partition audit;
- public data or paper → `cfdna-replay` using the same Route Pack implementation.

### 5. Issue the Discovery Brief

Use [discovery-brief-template.md](../_shared/assets/discovery-brief-template.md). Include:

- entry state and intended use;
- known specimens/data and decisive unknowns;
- selected domain Skill and route ID;
- selection and exclusion reasons;
- G0–G4 readiness snapshot;
- exact handoff prompt and next three actions.

Do not expand the complete wet-lab and pipeline plan here; the selected domain Skill produces the cfDNA Execution Pack.

## Routing quality check

Confirm that the selected route matches the intended use, prior-information state, biofluid, assay observability, longitudinal design, and validation architecture. A technically runnable file is not enough to override a mismatched study route.
