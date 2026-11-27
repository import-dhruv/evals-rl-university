## Concept

Pairwise comparisons are easier for humans than absolute grading and map directly to Bradley-Terry reward models. The trade-off is that they produce relative, not absolute, quality information.

## Mathematics

From n candidates, a tournament of comparisons gives a partial order. Bradley-Terry fits scalar scores by maximising the likelihood of observed wins. Transitivity is an assumption, not a fact.

## Real-world engineering application

Use balanced schedules so each candidate faces comparable opponents. Convert rankings to pairs carefully and record the conversion rule.

## Implementation notes

```python
p = sigmoid(score_a - score_b); loss = -log(p if a_wins else 1-p)
```

## Failure analysis and debugging

Assuming a win rate generalises to opponents never seen. Non-transitive cycles interpreted as noise without inspection. Too few comparisons per candidate.

## References and further reading

Bradley & Terry (1952).

## Experiment

Open the interactive visualisation attached to this lesson (type: `preference_curve`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
