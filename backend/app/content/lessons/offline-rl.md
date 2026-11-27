## Concept

Offline RL learns a policy from a fixed dataset of transitions without new environment interaction. The central challenge is distributional shift: the learned policy may visit actions absent from the data.

## Mathematics

Constrain the policy to the behaviour support, e.g. BCQ or conservative Q-learning: add a penalty that lowers Q for out-of-distribution actions. Evaluation must be offline too, using importance weighting or held-out returns.

## Real-world engineering application

Start with behaviour cloning as a baseline. Measure dataset coverage and report it with results. Validate offline metrics against a small online evaluation when possible.

## Implementation notes

```python
loss = ((Q(s,a) - target)**2).mean() + alpha*OOD_penalty
```

## Failure analysis and debugging

Assuming standard off-policy algorithms work offline; extrapolation error breaks them. Evaluating with on-policy rollouts when no environment is available. Ignoring dataset quality.

## References and further reading

Levine et al., arXiv:2006.04779; Fujimoto et al. BCQ.

## Experiment

Open the interactive visualisation attached to this lesson (type: `none`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
