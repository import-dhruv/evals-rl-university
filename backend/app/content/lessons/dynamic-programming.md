## Concept

When the environment model $P, R$ is known, we can solve an MDP by dynamic programming rather than sampling. Two classic algorithms:

- **Policy evaluation:** iteratively apply the Bellman expectation operator until $V^\pi$ converges.
- **Value iteration:** iteratively apply the Bellman optimality operator until $V^*$ converges.
- **Policy iteration:** alternate full policy evaluation and greedy improvement; usually converges in fewer outer iterations.

## Mathematics

Policy evaluation update:

$$
V_{k+1}(s) = \sum_a \pi(a|s)\sum_{s'}P(s'|s,a)[R(s,a,s') + \gamma V_k(s')].
$$

Value iteration update:

$$
V_{k+1}(s) = \max_a \sum_{s'}P(s'|s,a)[R(s,a,s') + \gamma V_k(s')].
$$

Both are contractions in the max-norm for $\gamma < 1$, so they converge to a unique fixed point. The stopping criterion is $\max_s |V_{k+1}(s) - V_k(s)| < \theta$.

## Interactive visual

The value heatmap and policy arrows show the result. The convergence chart plots max Bellman residual per iteration — a direct measurement of how fast the fixed point is approached.

## Engineering application

Dynamic programming is the ground truth you use to validate sampled algorithms. If your Q-learning implementation does not approach the value-iteration solution on the same small gridworld, something is wrong with your TD target or exploration schedule.

## Code

```python
for s in states:
    q_s = [sum(P[s2] * (R + gamma * V[s2]) for s2 in states) for a in actions]
    V[s] = max(q_s)
```

## Experiment

Run `value_iteration` and `policy_iteration` with the same seed and gamma. Compare their final policies and iteration counts. Change `theta` by an order of magnitude and see how many extra iterations you pay for negligible value changes.

## Failure modes

- Using an unnormalised transition matrix (rows must sum to 1).
- Stopping before the residual is small enough, then reading a policy off an unfinished value function.
- Ties in `argmax` resolved inconsistently across runs — document tie-breaking.

## References

- Sutton & Barto, Chapter 4.
- Bellman, R. E., *Dynamic Programming* (1957).
