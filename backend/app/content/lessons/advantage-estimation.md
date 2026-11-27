## Concept

Advantage measures how much better an action is than the policy average. Accurate advantages reduce variance without changing the policy gradient in expectation.

## Mathematics

A_t = Q(s_t,a_t) - V(s_t). GAE combines multi-step residuals with lambda: A = sum (gamma lambda)^l delta_{t+l}. Lambda interpolates bias and variance.

## Real-world engineering application

Implement GAE in reverse order over a rollout. Sweep lambda from 0 to 1 and compare learning stability. Normalise advantages per batch.

## Implementation notes

```python
adv = 0
for t in reversed(range(T)):
    adv = delta[t] + gamma*lam*(1-done[t])*adv
```

## Failure analysis and debugging

Computing GAE in forward order. Using rewards with a different discount than values. Normalising advantages per token rather than per batch.

## References and further reading

Schulman et al., arXiv:1506.02438.

## Experiment

Open the interactive visualisation attached to this lesson (type: `gd_path`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
