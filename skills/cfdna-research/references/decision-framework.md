# Research decision framework

## 1. Fix the claim before the feature

Choose one primary class:

- biological association or mechanism;
- analytical method development;
- case-control discrimination;
- early detection or screening;
- tissue-of-origin inference;
- prognosis, response, or longitudinal monitoring;
- minimal residual disease;
- prenatal, transplant, inflammatory, trauma, or other non-cancer use.

Define the estimand, evaluation unit, target population, time point, and strongest acceptable conclusion. A cohort can support exploratory biology while being unsuitable for a screening claim.

## 2. Audit cohort construction

Check inclusion, exclusions, recruitment site and period, reference standard, stage and disease spectrum, clinically relevant controls, matched or longitudinal structure, comorbidities, inflammation, pregnancy, exercise, smoking, trauma, medication, age, and sex as appropriate.

Treat outcome-site, outcome-batch, outcome-tube, outcome-library, and outcome-run alignment as possible non-identifiability, not a routine batch-correction problem.

## 3. Link assay to observable signal

Record biofluid, collection tube, processing delay, centrifugation, storage, freeze-thaw, extraction, library preparation, amplification, molecular identifiers, size selection, platform, read layout, read length, depth definition, alignment, duplicate policy, and reference build.

Confirm that the assay preserves the signal required by the method. Fragment ends, sizes, methylation states, and low-frequency variants are not interchangeable observables.

## 4. Build the analysis hierarchy

Assign each candidate to one role:

- primary analysis;
- key secondary analysis;
- sensitivity analysis;
- negative control;
- exploratory analysis;
- excluded.

Prefer complementary signal families and failure modes over many correlated variants of one feature.

## 5. Protect validation

- split by participant, not sample;
- keep repeated samples together;
- fit normalization, batch correction, imputation, feature selection, and tuning inside training folds;
- lock preprocessing and thresholds before final validation;
- keep external cohorts untouched by design choices;
- report calibration and operating points when the intended claim is predictive;
- distinguish technical replication from external validation.

## 6. Size honestly

Do not give a universal sample-size number. Specify primary endpoint, expected effect or precision, prevalence or sampling scheme, candidate predictor count after pre-specification, validation plan, expected failures, exclusions, and within-participant correlation. If inputs are insufficient, provide a simulation plan and label scenarios as illustrative.

## 7. Decide

End with proceed, revise, collect more information, collect more data, or stop. State the strongest defensible conclusion under the current design.
