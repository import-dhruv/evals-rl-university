## Concept

A hidden test set is kept private from model developers to prevent optimisation against the test items. It is the benchmark equivalent of a sealed exam.

## Mathematics

Let H be a held-out distribution. Reported generalisation is E_H[m]. If H is visible, developers can fit it and the estimate becomes biased upward. Maintain multiple rotated hidden sets to detect overfitting over time.

## Real-world engineering application

Implement server-side scoring with access logs and rate limits. Never expose per-item correctness through a public API. Publish only aggregate scores and checksums.

## Implementation notes

```python
if request.item_id in hidden_set: return aggregate_only
```

## Failure analysis and debugging

Hiding the test set but revealing per-example results through a leaderboard API. Reusing one hidden set for years. Letting annotators see the model outputs when writing hidden items.

## References and further reading

None — benchmark practice; see HELM arXiv:2211.09110.

## Experiment

Open the interactive visualisation attached to this lesson (type: `dashboard`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
