# Deep dive: production evaluation infrastructure

## Evaluation as a data pipeline

A production evaluation system is a deterministic data pipeline with typed stages: versioned dataset → prompt template → model adapter → scorer → aggregator → gate. Each stage must be reproducible from recorded inputs. The pipeline's contract is a manifest:

$$
M=\{\text{dataset\_hash},\ \text{prompt\_hash},\ \text{model\_id},\ \text{config},\ \text{seed},\ \text{code\_commit}\}.
$$

Any score without $M$ is an anecdote. Build the manifest automatically; humans cannot be trusted to record all six fields.

## Correct caching

Cache key must be the content hash of *every* input that can change the output:

```
key = sha256(dataset_hash || prompt_hash || model_id || decode_config || seed || case_id)
```

A missing component produces stale outputs that silently invalidate a comparison. Store the response with its full manifest, not just the text. Track hit rate, but treat a sudden jump in hit rate after a prompt change as a bug alarm.

## Orchestration and resource isolation

Express suites as DAGs with explicit dependencies. Model inference, judge calls and aggregation are separate resource classes: web requests must never block on a training or judging job. Use idempotent task keys so a retry does not double-count a case. Maintain a dead-letter queue and alert on task failures rather than silently dropping cases — a dropped case changes the denominator and therefore the metric.

## Regression gates

For a baseline $B$ and candidate $C$, compute paired differences per case. Gate on three conditions:

1. No statistically significant degradation on any critical cohort (McNemar or bootstrap, corrected for multiple cohorts).
2. Overall score not significantly below baseline.
3. All run manifests present and dataset hashes equal.

A raw score drop of 0.5 points is not a gate; a significant drop on the safety cohort is. Pre-register the gate before running the candidate.

## Versioning and immutability

Datasets, prompts, scorers and checkpoints are immutable objects addressed by hash or semantic version. Never overwrite a version in place. When a new version is promoted, update a pointer atomically and record who approved it. This is the only way to reproduce a score from six months ago.

## Observability of the eval system itself

Emit structured logs with `run_id`, `case_id`, `model_version`, `judge_version` and `cache_hit`. Monitor queue depth, cache hit rate, scorer failure rate and judge disagreement rate alongside quality metrics. Provide a replay endpoint that re-runs a single case from its recorded inputs — this turns a production incident into a debugging session instead of an argument.

## Worked example

A nightly suite of 5000 cases across 10 cohorts. A prompt change raises overall accuracy by 0.4 points but degrades the 'adversarial' cohort by 3.2 points. With $n=300$ in that cohort and 40 discordant pairs (32 worse, 8 better), McNemar's exact p-value is about 0.0003. The gate blocks the release despite the aggregate gain. Without cohort-level paired tests, the regression would have shipped.

## Failure modes

Running expensive suites inside web handlers. Caching by input text only. Comparing runs with different dataset hashes. Treating a flaky eval as a reason to re-run until it passes. Deleting old checkpoints after a deployment.

## Experiment in this platform

Run the same Q-learning experiment twice with the same seed and verify byte-identical metrics. Then change only the seed and compare. Inspect the stored manifest fields (`config`, `seed`, `duration_ms`) in `/api/experiments`. Write an explanation of which fields must match for a fair comparison.

## References

- Sculley et al., *Hidden Technical Debt in Machine Learning Systems*, NeurIPS 2015.
- MLflow and Weights & Biases documentation on experiment tracking.
