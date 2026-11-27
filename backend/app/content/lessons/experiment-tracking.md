## Concept

Experiment tracking records config, seed, code version, metrics and artifacts for every run. It turns scattered numbers into a searchable, comparable history.

## Mathematics

A tracking record must be immutable. Store metrics as time series where relevant, not just final scalars, and link each run to its dataset and prompt versions.

## Real-world engineering application

Log automatically from the runner; do not rely on manual notes. Make every report generated from tracked records so it cannot drift from the data.

## Implementation notes

```python
run.log({"reward": series, "seed": seed, "config": config})
```

## Failure analysis and debugging

Logging only the best run, editing results after the fact, or tracking metrics without config — which makes reproduction impossible.

## References and further reading

MLflow and Weights & Biases documentation; this platform's /api/experiments.

## Experiment

Open the interactive visualisation attached to this lesson (type: `dashboard`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
