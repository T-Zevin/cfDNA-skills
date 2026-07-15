# Risk and claim controls

## Pre-analytical red flags

- serum mixed with plasma;
- standard EDTA delays mixed with stabilizing tubes;
- different extraction methods when fragment length or end composition is an endpoint;
- size-selected mixed with non-size-selected libraries;
- single-end mixed with paired-end data for fragment-boundary analyses;
- library or enzymatic procedures that may alter observable ends;
- cases and controls processed in separate sites, periods, kits, lots, or runs;
- duplicate handling that differs by outcome.

Do not silently harmonize these differences. State whether the effect is identifiable with available data.

## Statistical red flags

- sample-level splitting of repeated participants;
- preprocessing before data partitioning;
- feature selection on the complete dataset;
- tuning on an external cohort;
- batch correction with outcome-confounded batches;
- high-dimensional modeling without locked features or nested validation;
- reporting only the best pipeline after trying many alternatives;
- no uncertainty interval or calibration assessment;
- treating multiple samples from one participant as independent.

## Clinical-claim red flags

- healthy-only controls used to claim population screening;
- selected late-stage cases used to claim early detection;
- case-control AUC presented as positive predictive value;
- no clinically relevant benign or symptomatic controls;
- no external validation across site, time, protocol, or population;
- threshold selected on the final test data;
- exploratory biomarker association described as diagnostic utility.

## Budget comparison

Use a Pareto table rather than naming a universal cheapest protocol. Compare signal preservation, sample failure, batching, required depth, computational burden, validation burden, and current price. Verify vendor prices and availability at the time of use.
