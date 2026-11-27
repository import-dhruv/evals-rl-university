## Concept

The Bellman optimality operator maps a value function to a one-step-improved value function. Repeated application converges to the optimal value function for discounted MDPs.

## Mathematics

T(V)(s) = max_a E[r + gamma V(s')]. T is a gamma-contraction in the max norm, so ||T V - T U||_inf <= gamma ||V-U||_inf and V* is its unique fixed point.

## Real-world engineering application

Use the contraction bound to choose a stopping threshold: after k iterations the error is at most gamma^k times the initial error. Compare value iteration to a model-free algorithm on the same small MDP.

## Implementation notes

```python
new_v[s] = max_a sum_s2 P[s,a,s2]*(R[s,a,s2] + gamma*V[s2])
```

## Failure analysis and debugging

Applying the operator with a non-normalised transition model. Stopping too early and reading a policy off an unfinished value function. Ties in argmax resolved inconsistently.

## References and further reading

Sutton & Barto Ch.4; Bellman, *Dynamic Programming* (1957).

## Experiment

Open the interactive visualisation attached to this lesson (type: `q_heatmap`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
