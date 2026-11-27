## Concept

An evaluation that only runs on a laptop is not engineering infrastructure. Production eval systems run continuously, cache expensive calls, version everything, and gate deployments.

Components:

1. **Dataset registry** — immutable versions with checksums.
2. **Runner** — deterministic, seeded, sandboxed, with per-case logging.
3. **Experiment store** — config, seed, metrics, series, logs, artifacts.
4. **Orchestrator** — schedules suites on pushes and nightly.
5. **Reporter** — compares against a baseline and blocks regressions.
6. **Observability** — tracks live quality drift after deployment.

## Mathematics

Regression detection is a repeated hypothesis-testing problem. If you run $m$ metric comparisons per release, the family-wise false-positive rate under independence is $1-(1-\alpha)^m$. At $\alpha=0.05$ and $m=20$, that is 64%. Apply Bonferroni ($\alpha/m$) or Benjamini–Hochberg before declaring a regression.

For drift detection, compare the distribution of live inputs to the evaluation set using population stability index:

$$
PSI = \sum_i (p_i^{live} - p_i^{ref})\log\frac{p_i^{live}}{p_i^{ref}}.
$$

PSI above ~0.2 warrants investigation.

## Interactive visual

The dashboard shows recent experiments with their seeds and metrics — the raw material for a regression report.

## Engineering application

A minimum viable continuous-eval pipeline: on every PR, run a fast deterministic suite; nightly, run the full suite with LLM judges; store all results with the commit SHA; open an issue when a statistically significant regression appears. Never let an eval job write to the production database.

## Code

```python
record = {
    "algorithm": name,
    "config": config,
    "seed": seed,
    "metrics": metrics,
    "dataset_checksum": checksum,
}
```

## Experiment

Run an experiment through the API, note the stored seed and config, then reproduce it with the same values. Compare metrics byte-for-byte. This is the core reproducibility contract this platform enforces.

## Failure modes

- Unversioned prompts or datasets breaking comparability.
- Caching stale results across model updates.
- Running expensive evals inside web request handlers (this platform routes heavy work to workers).
- Ignoring flaky tests instead of fixing the underlying variance.

## References

- Sculley et al., *Hidden Technical Debt in Machine Learning Systems*, NeurIPS 2015.
- MLflow and Weights & Biases documentation on experiment tracking.
