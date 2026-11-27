## Concept

TRPO constrains each policy update to a trust region measured by KL divergence from the previous policy. It targets monotonic improvement with a second-order optimisation step.

## Mathematics

Maximise E[pi_new/pi_old A] subject to E[KL(pi_old||pi_new)] <= delta. The constraint is solved approximately with conjugate gradients and a line search.

## Real-world engineering application

Implement TRPO once to understand why PPO exists. Monitor the realised KL; if it exceeds the target, the approximation failed. Use PPO in practice for simplicity.

## Implementation notes

```python
step = cg(fisher_vector_product, grad); line_search(step, kl<=delta)
```

## Failure analysis and debugging

Using an unconstrained update and calling it TRPO. Underestimating KL from too few samples. Computational cost on large networks.

## References and further reading

Schulman et al., arXiv:1502.05477

## Experiment

Open the interactive visualisation attached to this lesson (type: `ppo_clip`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
