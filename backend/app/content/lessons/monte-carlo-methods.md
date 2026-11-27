## Concept

Monte Carlo methods estimate values from complete episodes by averaging observed returns. They require no environment model and are unbiased, but have high variance.

## Mathematics

V(s) <- V(s) + alpha (G_t - V(s)), where G_t is the actual discounted return following s. Every-visit averages all visits; first-visit uses only the first occurrence in an episode.

## Real-world engineering application

Use MC as a baseline when you can generate full episodes. Compare its learning curve to TD on the same gridworld and explain the variance difference.

## Implementation notes

```python
returns[s].append(G); V[s] = sum(returns[s])/len(returns[s])
```

## Failure analysis and debugging

Learning from incomplete episodes. Mixing first-visit and every-visit conventions. High variance from long episodes making comparison noisy.

## References and further reading

Sutton & Barto Ch.5.

## Experiment

Open the interactive visualisation attached to this lesson (type: `trajectory`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
