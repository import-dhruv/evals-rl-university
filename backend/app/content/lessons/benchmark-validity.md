## Concept

Validity asks whether a benchmark measures the capability it claims. Construct validity, content validity and criterion validity are distinct checks.

## Mathematics

Construct validity: do tasks operationalise the definition? Content validity: is the domain coverage adequate? Criterion validity: do scores correlate with independent measures of the same capability?

## Real-world engineering application

Write the construct definition before task creation. Have experts review coverage. Correlate benchmark scores with human performance or downstream outcomes and report the correlation.

## Implementation notes

```python
corr = pearson(benchmark_scores, independent_capability_scores)
```

## Failure analysis and debugging

A 'reasoning' benchmark that mostly tests reading comprehension. No independent criterion. Changing the construct after seeing which model wins.

## References and further reading

HELM arXiv:2211.09110.

## Experiment

Open the interactive visualisation attached to this lesson (type: `dashboard`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
