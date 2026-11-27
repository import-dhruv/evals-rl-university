## Concept

The value model estimates expected return from each token position, providing a baseline for advantage estimation. A badly fitted value model adds noise to the policy gradient.

## Mathematics

Train V to predict discounted reward-to-go from rollouts. Advantages: A_t = r_t + gamma V(s_{t+1}) - V(s_t), refined by GAE with lambda. Clip value updates to avoid instability.

## Real-world engineering application

Track value loss and explained variance. Compare against a no-value baseline (GRPO-style group advantages) when memory is constrained.

## Implementation notes

```python
A = r + gamma*V_next - V; value_loss = ((V - returns)**2).mean()
```

## Failure analysis and debugging

Using a value model trained on a different reward scale. Letting value loss dominate total loss. Ignoring terminal handling in targets.

## References and further reading

Schulman et al. GAE arXiv:1506.02438.

## Experiment

Open the interactive visualisation attached to this lesson (type: `gd_path`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
