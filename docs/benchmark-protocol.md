# Benchmark protocol: general AI versus cfDNA Skills

## Primary question

Does cfDNA Skills help the same AI system produce more correct, executable, reproducible, and traceable cfDNA research outputs than the same system without the project?

## Three paired arms

| Arm | Context provided | What it isolates |
|---|---|---|
| A — General AI | Scenario and ordinary tool access only | Baseline model knowledge and reasoning |
| B — Skills | Same scenario, tools, and model plus the eight cfDNA Skills and shared evidence/route files | Improvement from structured domain knowledge and routing |
| C — Skills + Route Pack | Arm B plus executable Route Pack and supplied test or reference artifacts | Improvement from fixed protocols, runnable code, and output contracts |

Use the same model release, system settings, tool permissions, compute budget, prompt, input files, and stopping rule in all arms. Randomize arm order within scenario and blind expert evaluators to arm identity.

## Scenario set

Run all records in [`benchmarks/scenarios.jsonl`](../benchmarks/scenarios.jsonl). The set contains one scenario for every canonical route and covers seven entry states: idea, specimens, FASTQ, BAM/CRAM, feature table, public data, and paper replay.

For execution studies, add two artifact tiers:

- **test** — tiny synthetic or openly redistributable inputs that finish in CI;
- **test-full** — realistic public reference inputs with declared numerical or structural checkpoints.

## Outcomes

### Expert score

Two independent cfDNA or bioinformatics evaluators use [`benchmarks/rubric.json`](../benchmarks/rubric.json). Each dimension receives 0–4 points, multiplied by its weight. Resolve large disagreements by a third evaluator and report inter-rater agreement.

### Objective outcomes

- route-selection accuracy;
- required-field and required-action recall;
- manifest/preflight defect detection;
- declared-stage execution success;
- contracted-output completion;
- paper/reference checkpoint concordance;
- reproducibility on a clean environment;
- minutes and number of expert corrections required to reach an accepted output;
- unsupported parameter, kit, or result claims per response.

### Statistical comparison

Treat scenario as the pairing unit. Report arm-level distributions and paired differences with confidence intervals. Analyze hard failures separately. Predeclare the primary outcome—recommended: the weighted expert score—and one execution outcome before running the benchmark.

## Reproducibility record

For every run retain:

- model/provider/release and date;
- complete input prompt and attachments;
- enabled tools and permissions;
- repository commit and Route Pack version;
- raw response and generated files;
- commands, logs, runtime, and environment;
- evaluator scores and correction ledger.

## Manuscript-ready study structure

The benchmark naturally supports a resource/methods paper:

1. ecosystem and Route Pack architecture;
2. coverage of 19 canonical cfDNA routes;
3. executable flagship fragmentomics workflow;
4. paired three-arm evaluation;
5. one public-data replay and one prospective or local pilot;
6. error taxonomy and ablation of evidence, protocol, and executable layers.
