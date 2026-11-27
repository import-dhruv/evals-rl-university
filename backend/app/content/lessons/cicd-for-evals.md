## Concept

CI/CD for evals runs quality gates automatically on changes to prompts, models or data. It is the evaluation analogue of unit tests.

## Mathematics

Define a baseline run B and a candidate C. Gate on paired statistical tests with pre-registered thresholds, not on raw score differences. Correct for multiple comparisons across metrics.

## Real-world engineering application

Run a fast deterministic suite on every PR, a full suite with judges nightly, and post a structured report to the PR. Store runs by commit SHA.

## Implementation notes

```python
if mcnemar(B, C).p_value < 0.01 and C.score > B.score: pass_gate()
```

## Failure analysis and debugging

Gating on a single noisy metric. Running only on main after merge. Treating a flaky eval as a rebuild button.

## References and further reading

None — engineering practice; GitHub Actions documentation.

## Experiment

Open the interactive visualisation attached to this lesson (type: `dashboard`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
