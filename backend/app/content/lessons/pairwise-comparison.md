## Concept

Pairwise comparison asks which of two responses is better. It is easier for humans and judges than absolute scoring, and it maps naturally to preference modelling. The output is a win rate or a fitted preference probability.

## Mathematics

Bradley-Terry models P(A > B) = sigma(s_A - s_B). Given comparisons, fit scores by maximum likelihood. Win rate alone is non-transitive and depends on which opponents were sampled.

## Real-world engineering application

Randomise presentation order and average both orders to cancel position bias. Use a round-robin or balanced schedule so every candidate faces similar opponents.

## Implementation notes

```python
p_a_beats_b = 1 / (1 + math.exp(-(score_a - score_b)))
```

## Failure analysis and debugging

Non-transitive preferences, position bias, and drawing conclusions from a small number of comparisons. Ignoring ties when the rubric permits them.

## References and further reading

Bradley & Terry (1952); Zheng et al., arXiv:2306.05685.

## Experiment

Open the interactive visualisation attached to this lesson (type: `preference_curve`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
