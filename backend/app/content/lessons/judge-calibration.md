## Concept

Calibration means the judge's reported confidence matches empirical accuracy. A judge that says '90% sure' should be right about 90% of the time. Without calibration, judge scores cannot be compared across tasks or versions.

## Mathematics

Compute reliability bins: for confidence c in [0,1], bin cases and compare mean confidence to empirical agreement. Expected calibration error ECE = sum_b (n_b/N) |acc_b - conf_b|. Lower is better.

## Real-world engineering application

Collect a human-labelled calibration set covering the difficulty range, fit a mapping from raw judge scores to calibrated probabilities, and re-run calibration on every prompt or model change.

## Implementation notes

```python
ece = sum(n_b/N * abs(acc_b - conf_b) for b in bins)
```

## Failure analysis and debugging

Calibrating on easy cases only, then deploying on hard ones. Reporting accuracy without confidence. Ignoring temperature effects on judge confidence.

## References and further reading

Guo et al., *On Calibration of Modern Neural Networks* (2017); judge-bias lab in this platform.

## Experiment

Open the interactive visualisation attached to this lesson (type: `judge_bias`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
