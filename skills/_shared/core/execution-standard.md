# cfDNA execution standard

Use this standard in every cfDNA Skills route.

## Three entry modes

- **Plan** — no experiment has started. Produce collection, processing, assay, sequencing, analysis, and acceptance plans.
- **Run** — samples or data already exist. Inspect compatibility before selecting or executing the route.
- **Replay** — use a published/public dataset to reproduce a canonical method and establish a working reference baseline.

## Route discipline

1. Select one primary route before discussing optional analyses.
2. Prefer an as-published protocol and implementation when the user requests reproduction.
3. Record the paper, supplement, kit manual, software revision, reference assets, and dataset behind every route.
4. Never silently substitute a kit, chemistry, genome build, filter, parameter, or implementation.
5. Label a substitution as reported, verified equivalent, operational alternative, or unvalidated adaptation.
6. Keep sample, wet-lab, sequencing, computational, and claim-level acceptance gates separate.
7. Stop a route at the first failed gate that invalidates downstream interpretation; provide the test needed to reopen it.

## Stage gates

| Gate | Required decision |
|---|---|
| G0 Intended use | The population, endpoint, time point, and intended conclusion are explicit |
| G1 Specimen | Biofluid, collection, processing, storage, volume, and participant mapping are usable |
| G2 Assay | Input amount, chemistry, controls, batch allocation, and protocol revision are fixed |
| G3 Sequencing | Layout, depth, read length, indexes/UMIs, platform, and deliverables meet the route |
| G4 Data | Files, reference build, read groups, molecule observability, and metadata pass inspection |
| G5 Features | Intermediate counts and feature distributions meet predeclared checks |
| G6 Result | The final output matches the route's validation target and intended claim |

## Evidence hierarchy

Use the original study and supplement for scientific definitions, the official kit manual for operational steps, the official repository for code behavior, and the official data repository for access conditions. Use reviews for orientation rather than parameter reconstruction.
