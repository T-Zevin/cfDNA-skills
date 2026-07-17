# cfDNA Bench

cfDNA Bench measures whether cfDNA Skills improves real research work, not only whether an answer sounds fluent. It contains one canonical scenario for each of the 19 routes and spans idea-only planning, real specimens, FASTQ, BAM/CRAM, feature tables, public data, and paper replay.

- [`scenarios.jsonl`](scenarios.jsonl) — versioned prompts and required decisions
- [`rubric.json`](rubric.json) — blinded 100-point scoring contract
- [`../docs/benchmark-protocol.md`](../docs/benchmark-protocol.md) — three-arm evaluation design

Validate the suite:

```bash
python skills/_shared/scripts/validate_benchmarks.py
```

Benchmark outputs should retain the model, date, tools, Skill commit, Route Pack version, prompt, response, generated files, execution logs, evaluator scores, and correction time.
