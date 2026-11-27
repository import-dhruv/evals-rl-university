## Concept

Distributional RL models the full distribution of returns rather than its expectation. It gives richer learning signals and can improve stability.

## Mathematics

The Bellman operator acts on return distributions: Z(s,a) = R + gamma Z(s',a'). C51 projects onto a fixed support; QR-DQN learns quantile locations.

## Real-world engineering application

Plot learned return distributions, not just means. Verify that the mean of the distribution matches a conventional value estimate.

## Implementation notes

```python
target_dist = project(r + gamma*Z_next, support)
```

## Failure analysis and debugging

Ignoring projection error in categorical methods. Comparing quantiles across methods with different supports. Treating risk sensitivity as a free improvement.

## References and further reading

Bellemare et al., arXiv:1707.06887; Dabney et al., arXiv:1710.10044.

## Experiment

Open the interactive visualisation attached to this lesson (type: `none`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
