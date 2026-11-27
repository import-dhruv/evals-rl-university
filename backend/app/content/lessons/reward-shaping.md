## Concept

Reward shaping adds auxiliary rewards to accelerate learning. Potential-based shaping preserves the optimal policy, while arbitrary shaping can change the task.

## Mathematics

Potential-based shaping: r' = r + gamma Phi(s') - Phi(s). This adds zero to any return and therefore leaves the optimal policy unchanged. Non-potential shaping does not have this guarantee.

## Real-world engineering application

Use potential-based shaping when you need dense feedback. Verify with a scripted policy that shaping does not alter the ranking of goals. Remove shaping for final evaluation.

## Implementation notes

```python
shaped = r + gamma*Phi(s2) - Phi(s)
```

## Failure analysis and debugging

Adding a bonus for speed when the goal is accuracy. Forgetting to discount the potential difference. Leaving shaping in the final metric.

## References and further reading

Ng, Harada & Russell, *Policy Invariance Under Reward Transformations* (1999).

## Experiment

Open the interactive visualisation attached to this lesson (type: `trajectory`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
