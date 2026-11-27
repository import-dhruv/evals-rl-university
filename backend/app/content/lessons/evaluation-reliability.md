## Concept

Reliability asks whether an evaluation gives the same answer under repeat measurement. Low reliability means your observed differences are mostly noise. Split-half reliability and test-retest reliability are the standard checks.

## Mathematics

For k items, split into two halves and compute each model's scores s_a, s_b; the Pearson correlation between halves estimates reliability. The Spearman-Brown prediction r_new = 2r / (1+r) estimates reliability if the test were doubled in length.

## Real-world engineering application

Run the same model twice on the same dataset with different seeds and compare scores. Add items until the confidence interval on model differences is narrower than the effect size you care about.

## Implementation notes

```python
r_new = 2*r/(1+r)  # Spearman-Brown correction
```

## Failure analysis and debugging

Using a 20-item benchmark to claim a 2-point improvement. Short tests have wide intervals; many 'state of the art' differences are within noise.

## References and further reading

None — classical measurement theory. See the significance lesson for confidence intervals.

## Experiment

Open the interactive visualisation attached to this lesson (type: `confidence_intervals`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
