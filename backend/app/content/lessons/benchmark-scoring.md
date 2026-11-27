## Concept

Scoring converts model outputs into numbers. The scorer is part of the benchmark definition and must be deterministic, versioned and auditable.

## Mathematics

For exact tasks use indicator metrics; for graded tasks use rubrics or judges with calibrated agreement. Always report the scorer version and any normalisation policy. Provide per-case scores for debugging.

## Real-world engineering application

Unit-test the scorer on hand-labelled edge cases. Run two independent scorer implementations on a sample and investigate disagreement. Publish the scorer with the dataset.

## Implementation notes

```python
assert scorer("Paris.", "paris", normalize=True) == 1
```

## Failure analysis and debugging

Scoring bugs that systematically favour one output format. Judges used without calibration. Silent exceptions that drop cases from the denominator.

## References and further reading

HELM arXiv:2211.09110; SWE-bench arXiv:2310.06770.

## Experiment

Open the interactive visualisation attached to this lesson (type: `per_case_table`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
