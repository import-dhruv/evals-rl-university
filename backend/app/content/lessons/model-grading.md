## Concept

Model grading uses one language model to evaluate another's output. It is a measurement instrument with known failure modes, not an oracle. Reliability depends on the judge's capability relative to the task and on prompt design.

## Mathematics

Judge error can be decomposed into bias b and variance v around human labels: observed = truth + b + noise. Position, verbosity and self-preference are systematic components of b. Calibrate by regressing judge scores on human scores.

## Real-world engineering application

Use stronger or equal-capability judges, blind them to model identity, run both answer orders, and keep a human audit set. Report agreement and kappa with confidence intervals.

## Implementation notes

```python
decisions = [judge(a, b), judge(b, a)]  # order-averaged pair
```

## Failure analysis and debugging

Using a weaker judge for a hard task, exposing identity cues, and never re-calibrating after a judge upgrade. Treating judge disagreement as model disagreement.

## References and further reading

Zheng et al., arXiv:2306.05685; Bavaresco et al. (2024).

## Experiment

Open the interactive visualisation attached to this lesson (type: `judge_bias`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
