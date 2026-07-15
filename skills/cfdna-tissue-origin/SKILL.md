---
name: cfdna-tissue-origin
description: Build an end-to-end cfDNA tissue-of-origin, cell-death, organ-injury, chromatin, or gene-regulation research Execution Pack using methylation deconvolution, nucleosome/WPS and transcription-start-site fragmentation, or cfChIP-seq. Use for non-cancer physiological and disease studies, reference-atlas analysis, cell-type contribution, tissue injury, inflammatory or autoimmune research, organ damage, and paper or public-data replay of tissue-origin methods.
---

# cfDNA Tissue Origin

Choose a biological signal whose reference system can answer the tissue or cell-state question. Do not treat methylation, nucleosome, and cfChIP outputs as interchangeable evidence.

Read [evidence-policy.md](../_shared/core/evidence-policy.md), [terminology.md](../_shared/core/terminology.md), [execution-standard.md](../_shared/core/execution-standard.md), [route-pack-standard.md](../_shared/core/route-pack-standard.md), [preanalytic-intake.md](../_shared/core/preanalytic-intake.md), and [routes.md](references/routes.md).

## Build the tissue-origin route

1. Classify Plan, Run, or Replay mode.
2. Fix target organ/cell type, biological event, population, time point, comparison, and whether the output is abundance, activity, injury, or gene-regulatory state.
3. Select `origin-methylation-deconvolution`, `origin-nucleosome-wps`, or `origin-cfchip`.
4. Search route, literature, method, and resource records:

```bash
python ../_shared/scripts/query_routes.py --skill cfdna-tissue-origin
python ../_shared/scripts/query_atlas.py literature --text "tissue of origin"
python ../_shared/scripts/query_atlas.py methods --text "WPS"
```

5. Lock the reference atlas, loci/features, genome build, assay chemistry, pipeline revision, normalization, output unit, and validation tissue/event.
6. Separate changes in total cfDNA concentration from changes in relative tissue contribution.
7. Represent hematopoietic background, inflammation, renal/hepatic clearance, and other plausible contributors in the design.
8. Deliver the [cfDNA Execution Pack](../_shared/assets/execution-pack-template.md).

## Tissue-origin-specific gates

- The target cell or tissue is represented in the reference system.
- Reference and study assay technologies are compatible.
- Output units and compositional constraints are explicit.
- WPS/nucleosome features pass fragment observability and depth checks.
- cfChIP antibody, mark, background, and reference programs are locked.
- Orthogonal tissue-injury or biological validation is predeclared.

## Handoff

Route cancer early detection to `cfdna-cancer-screening`, cancer classification to `cfdna-cancer-profiling`, and donor attribution to `cfdna-transplant`.
