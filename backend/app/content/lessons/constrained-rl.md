## Concept

Constrained RL adds explicit limits to the optimisation problem. In LLM post-training the constraint is typically KL to a reference policy.

## Mathematics

Maximise E[r] subject to E[KL(pi||pi_ref)] <= delta. Solve with a Lagrangian multiplier beta. The reward-KL frontier shows the price of improvement.

## Real-world engineering application

Plot reward versus realised KL at several beta values. Choose beta from the frontier, not from a single run. Monitor KL per token, not just total.

## Implementation notes

```python
objective = reward - beta*kl_to_reference
```

## Failure analysis and debugging

Using an estimated KL that is biased low. Letting beta go to zero. Treating the constraint as a soft suggestion rather than a hard limit.

## References and further reading

Schulman et al. TRPO arXiv:1502.05477; Ouyang et al. arXiv:2203.02155.

## Experiment

Open the interactive visualisation attached to this lesson (type: `ppo_clip`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
