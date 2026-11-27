## Concept

REINFORCE is the Monte Carlo policy gradient algorithm. It samples complete episodes and increases the log-probability of actions proportional to the observed return.

## Mathematics

grad J = E[sum_t grad log pi(a_t|s_t) G_t]. Subtract a baseline b(s_t) to reduce variance without changing the expectation: G_t - b(s_t).

## Real-world engineering application

Implement with a simple value-network baseline. Use returns normalised per batch. Expect high variance; compare with an actor-critic variant.

## Implementation notes

```python
loss = -(log_prob * (G - baseline)).mean()
```

## Failure analysis and debugging

Using rewards from future actions that do not depend on the current action. No baseline, leading to noisy gradients. Forgetting to discount returns.

## References and further reading

Williams (1992); Sutton & Barto Ch.13.

## Experiment

Open the interactive visualisation attached to this lesson (type: `gd_path`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
