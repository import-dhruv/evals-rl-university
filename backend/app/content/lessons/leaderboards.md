## Concept

A leaderboard ranks systems by benchmark scores. Because ranks are unstable when differences are small, a leaderboard must present uncertainty and evaluation conditions, not just an ordered list.

## Mathematics

Rank by a pre-registered primary metric; show confidence intervals and statistical ties. Use a bootstrap of paired differences to group systems whose scores are not distinguishable.

## Real-world engineering application

Freeze evaluation versions, display submission dates and model identifiers, and prevent selective resubmission until significance is reached. Include a 'last evaluated' timestamp.

## Implementation notes

```python
ties = group where ci_difference crosses zero
```

## Failure analysis and debugging

Ranking by point estimates with overlapping intervals. Allowing unlimited resubmissions that overfit the test set. Hiding which judge or prompt version produced a score.

## References and further reading

HELM arXiv:2211.09110; Chatbot Arena arXiv:2306.05685.

## Experiment

Open the interactive visualisation attached to this lesson (type: `dashboard`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
