## Concept

Regression testing checks that a change has not degraded previously working behaviour. For AI systems it uses paired cases and statistical thresholds.

## Mathematics

Freeze a baseline run with per-case correctness. For each candidate, compute discordant pairs and apply McNemar's test. Block the merge if a critical cohort degrades significantly.

## Real-world engineering application

Keep regression cases stable and versioned. Add a new case whenever a production bug is found, so the suite grows with observed failures.

## Implementation notes

```python
if mcnemar(base.correct, cand.correct).p < alpha and cand.worse: block()
```

## Failure analysis and debugging

Comparing against a baseline from a different dataset version. Ignoring improvements that mask regressions in a critical cohort. Using unpaired tests.

## References and further reading

None — software engineering plus the significance lesson.

## Experiment

Open the interactive visualisation attached to this lesson (type: `confidence_intervals`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
