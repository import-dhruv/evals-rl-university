## Concept

Policy evaluation computes V^pi for a fixed policy by iteratively applying the Bellman expectation operator. It is the inner loop of policy iteration and a building block of actor-critic methods.

## Mathematics

V_{k+1}(s) = sum_a pi(a|s) sum_s' P(s'|s,a)[R + gamma V_k(s')]. Each sweep is a contraction, so convergence is guaranteed for gamma<1.

## Real-world engineering application

Use in-place updates for speed or two arrays for reproducibility; document which you used. Monitor max Bellman residual rather than a fixed iteration count.

## Implementation notes

```python
V[s] = sum(pi[a] * sum(P[s,a,s2]*(R+gamma*V[s2])))
```

## Failure analysis and debugging

Using the optimality max operator instead of the policy expectation. Stopping when the change in a single state is small. Not handling terminal states as absorbing.

## References and further reading

Sutton & Barto Ch.4.

## Experiment

Open the interactive visualisation attached to this lesson (type: `q_heatmap`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
