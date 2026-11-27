## Concept

TD learning combines Monte Carlo sampling with bootstrapping: it updates estimates toward a target that includes another estimate. This reduces variance but introduces bias.

## Mathematics

TD(0): V(s) <- V(s) + alpha [r + gamma V(s') - V(s)]. The bracket is the TD error. It can be computed online without waiting for episode completion.

## Real-world engineering application

Implement TD(0) prediction first, then add control. Compare TD and MC learning curves at several step sizes; TD usually learns faster but can be biased early in training.

## Implementation notes

```python
delta = r + gamma*V[s2] - V[s]; V[s] += alpha*delta
```

## Failure analysis and debugging

Using the reward from the wrong transition. Updating a terminal state as if it had a successor. Alpha too high causing oscillation around the fixed point.

## References and further reading

Sutton & Barto Ch.6.

## Experiment

Open the interactive visualisation attached to this lesson (type: `q_heatmap`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
