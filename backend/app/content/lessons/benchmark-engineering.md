## Concept

A benchmark is an operational definition of a capability. Building one is an engineering task: you must decide what the task is, how it is scored, how leakage is prevented, and what a score means. A bad benchmark is worse than none — it rewards the wrong behaviour.

Design steps: define the capability, collect or generate tasks, write a scorer, split train/dev/hidden test, run baselines, measure human performance, check for contamination, and publish the dataset card with version and checksum.

## Mathematics

**Contamination detection.** For a candidate benchmark item $q$ and training corpus $C$, compute n-gram overlap:

$$
\operatorname{overlap}(q, C) = \max_{c \in C} \frac{|N_k(q) \cap N_k(c)|}{|N_k(q)|}.
$$

High overlap does not prove memorisation, but it flags items for manual review. Report the fraction of items above a threshold.

**Benchmark reliability.** Split-half reliability estimates whether the benchmark measures a stable trait: split items into two halves, compute each model's score on both, and report the correlation. Low correlation means too few items or too much noise.

## Interactive visual

The benchmark lab shows a per-case table: prediction, reference, correctness. Inspecting individual failures — not just the aggregate — is how you discover that your scorer is broken.

## Engineering application

Hidden test sets should never be queryable through an API that the model developer can call repeatedly. Keep them server-side, rotate them, and log access. Version every dataset with a checksum so a leaderboard entry can be reproduced later.

## Code

```python
def exact_match(predictions, references):
    return sum(norm(p) == norm(r) for p, r in zip(predictions, references)) / len(references)
```

## Experiment

Run a benchmark through `POST /api/evals/benchmark/run` on `qa10`, deliberately include one wrong prediction, and inspect the per-case record. Then change the dataset version string and verify that runs are distinguished.

## Failure modes

- **Train/test leakage** through public examples or data scraped after the benchmark shipped.
- **Scoring bugs** that reward formatting rather than correctness.
- **Benchmark saturation** where all frontier models tie near 100%.
- **Dimension collapse** where a "reasoning" benchmark is really testing reading comprehension.

## References

- HELM, arXiv:2211.09110.
- SWE-bench, arXiv:2310.06770.
- AgentBench, arXiv:2308.03688.
