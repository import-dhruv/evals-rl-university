## Concept

Conditional probability updates beliefs when new information arrives. In RL, state transitions and observation models are conditional distributions, and Bayesian filters rely on Bayes' rule.

## Mathematics

Bayes: P(H|E) = P(E|H)P(H)/P(E). The denominator P(E) normalises across hypotheses. Odds form: posterior odds = likelihood ratio * prior odds.

## Real-world engineering application

Use frequency trees to check intuition, then implement small discrete Bayes updates. Keep track of the prior explicitly; changing it silently is a common source of incorrect conclusions.

## Implementation notes

```python
posterior = likelihood * prior / normaliser
```

## Failure analysis and debugging

Base-rate neglect: ignoring a small prior even with a strong likelihood. Confusing sensitivity with positive predictive value. Conditioning on an event with zero probability.

## References and further reading

None — standard probability.

## Experiment

Open the interactive visualisation attached to this lesson (type: `monte_carlo`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
