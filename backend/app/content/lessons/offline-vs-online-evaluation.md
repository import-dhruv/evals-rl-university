## Concept

Offline evaluation runs before deployment on a fixed dataset; it is cheap, reproducible and controllable. Online evaluation measures real traffic with A/B tests or shadow traffic; it is realistic but noisy, slow and confounded by user behaviour.

## Mathematics

Offline scores estimate E[D_train][m]; online scores estimate E[D_live][m]. When D_live shifts, offline gains can disappear. Track the distribution gap with a population stability index or embedding-distance metric.

## Real-world engineering application

Use offline eval as a fast gate, then validate high-impact changes online with a pre-registered hypothesis and powered sample size. Keep an offline regression suite that mirrors critical live cohorts.

## Implementation notes

```python
psi = sum((p_live - p_ref) * log(p_live / p_ref))  # distribution drift
```

## Failure analysis and debugging

Deploying on offline gains alone when the eval set is stale. Running online tests without correcting for multiple peeks or novelty effects.

## References and further reading

None — standard experimentation practice. See Koh et al., *WILDS* (arXiv:2012.07421) on distribution shifts.

## Experiment

Open the interactive visualisation attached to this lesson (type: `dashboard`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
