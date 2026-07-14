---
name: cfdna-research
description: Design and critically audit evidence-grounded cell-free DNA (cfDNA/ctDNA) studies and produce a cfDNA Research Passport. Use for research questions, cohort design, biospecimen and pre-analytical planning, assay and sequencing choices, method prioritization, public-dataset reuse, sample size or budget scenarios, validation strategy, leakage and confounding review, fragmentomics, methylation, copy-number, mutation, tissue-of-origin, early detection, monitoring, MRD, prenatal, transplant, or other cfDNA study planning.
---

# cfDNA Research

Convert a cfDNA research idea, cohort, protocol, or analysis proposal into an auditable decision artifact. Prioritize defensible claims over long tool lists.

## Governing rules

1. Separate **Verified**, **Inferred**, **Assumed**, and **Unknown** information.
2. Separate biological feasibility, technical feasibility, statistical validity, and clinical utility.
3. Never invent pre-analytical details, accessions, software versions, parameters, effect sizes, or performance.
4. Match every recommended analysis to the assay, file type, fragment information, depth, reference build, cohort, and intended claim.
5. Classify every proposed analysis as **Supported**, **Conditional**, **Exploratory**, or **Unsupported**.
6. State exclusion reasons. Do not return an unranked catalogue.
7. Use original papers, official repositories, official software documentation, and registered studies. Verify unstable facts online when possible.
8. Keep discovery, tuning, internal validation, and external validation independent.
9. Do not translate selected case-control discrimination into screening or clinical utility claims.
10. Match the user's language while preserving software names, identifiers, and machine-readable field names.

Read [evidence-policy.md](../_shared/core/evidence-policy.md) for evidence grades, [terminology.md](../_shared/core/terminology.md) for controlled labels, and [decision-framework.md](references/decision-framework.md) for the complete workflow.

## Build the Research Passport

### 1. Normalize the intended claim

Extract or mark unknown:

- research objective and intended use;
- target population and comparison;
- unit of analysis and time point;
- biofluid and pre-analytical workflow;
- assay, library, read layout, depth, and reference genome;
- available files and metadata;
- discovery and validation structure;
- budget, compute, access, and timeline constraints.

Ask only for missing information that would materially change the decision. If it remains unavailable, branch the recommendation by assumption.

### 2. Audit the design before selecting methods

Check outcome-site-batch separation, participant-level splitting, clinically relevant controls, spectrum effects, repeated samples, missingness, preprocessing leakage, and external-validation independence. Read [risk-controls.md](references/risk-controls.md) whenever prediction or clinical interpretation is involved.

### 3. Query the Evidence Atlas

Use the shared deterministic query tool rather than manually scanning the registries:

```bash
python ../_shared/scripts/query_atlas.py datasets --text cancer --assay low-pass-wgs
python ../_shared/scripts/query_atlas.py methods --text fragment --input-format bam
python ../_shared/scripts/query_atlas.py literature --topic fragmentomics --role method
```

Use the literature registry to identify field-defining studies, method papers, independent validations, benchmarks, and reusable resources before prioritizing an analysis. Treat all Atlas results as curated leads, then recheck access, license, version, maintenance, and exact cohort details against primary sources.

### 4. Create the feasibility envelope

For each candidate analysis, record:

- scientific signal and intended role;
- compatibility status;
- exact input and metadata requirements;
- inclusion and exclusion reasons;
- dominant bias and failure mode;
- implementation and license;
- validation evidence;
- safest alternative.

### 5. Deliver the artifact

Follow [passport-contract.md](references/passport-contract.md). Use [research-passport-template.md](assets/research-passport-template.md) when writing a file. Append a machine-readable JSON or YAML manifest whenever it can support later execution or review.

### 6. Self-audit

Before finalizing, confirm that:

- unknowns remain visible;
- no method assumes an unverified input property;
- pre-analytical variables are not silently harmonized;
- feature definitions and filters are explicit;
- no participant crosses data partitions;
- learned preprocessing is fit inside training data;
- external data are not used for tuning;
- clinical language does not exceed the study design;
- every consequential claim has a primary source or a reduced confidence label.

## Route specialized tasks

- Route paper-to-protocol reconstruction and reproduction planning to `cfdna-reproduce`.
- Route FASTQ/BAM/CRAM/sample-manifest readiness and deterministic file checks to `cfdna-inspect`.
- Use this skill to synthesize their outputs into the final Research Passport.

## Boundaries

- Do not provide patient-specific diagnosis or treatment advice.
- Do not claim regulatory readiness or clinical validity from exploratory research.
- Do not reproduce third-party code or restricted data without permission; link and record provenance instead.
