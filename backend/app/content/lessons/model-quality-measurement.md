## Concept

Model quality is multidimensional: capability, reliability, safety, calibration, efficiency and robustness. A single score hides trade-offs, so production evaluation reports a vector of metrics with uncertainty.

## Mathematics

Aggregate with a scoring vector s = (s_1,...,s_k) and report each component with a bootstrap interval. When combining into one number, state the weights explicitly: S = sum_i w_i s_i with sum_i w_i = 1. Weighted sums can hide a catastrophic failure in one dimension.

## Real-world engineering application

Choose metrics that map to user costs: false positives in a harmful-content classifier are more costly than false negatives in a search snippet. Report per-cohort scores, not just the macro average.

## Implementation notes

```python
scores = {"accuracy": 0.82, "safety": 0.97, "latency_p95": 420}
# never collapse these into one number without justification
```

## Failure analysis and debugging

Goodhart's law: once a metric becomes a target, it stops being a good measure. A model can optimise token length, formatting or keyword stuffing to please a judge without improving real quality.

## References and further reading

HELM arXiv:2211.09110; RAGAS arXiv:2309.15217 on multi-metric RAG evaluation.

## Experiment

Open the interactive visualisation attached to this lesson (type: `dashboard`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
