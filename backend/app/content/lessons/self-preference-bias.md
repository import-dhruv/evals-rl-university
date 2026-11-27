## Concept

Self-preference bias occurs when a judge favours outputs from its own model family. It can systematically inflate scores for one system in a leaderboard.

## Mathematics

Add an indicator self_i for whether candidate i shares the judge family and estimate gamma_self in the preference logit. Measure it by pairing identical content with different superficial family markers.

## Real-world engineering application

Blind the judge to model identity, remove stylistic fingerprints where appropriate, and include judges from a different family in the panel. Report cross-family agreement.

## Implementation notes

```python
same_family = [judge(own, other), judge(other, own)]
```

## Failure analysis and debugging

Letting the judge see model names, using the same model as both generator and judge without a blind audit, and ignoring family effects in close comparisons.

## References and further reading

Zheng et al., arXiv:2306.05685.

## Experiment

Open the interactive visualisation attached to this lesson (type: `judge_bias`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
