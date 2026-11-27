## Concept

Planning evaluation asks whether an agent can decompose a goal into an executable sequence of steps that respects constraints. It tests lookahead, ordering and adaptation to feedback.

## Mathematics

A plan is valid if executing it reaches the goal under the environment dynamics. Compare plan length to an optimal reference to measure efficiency, and count constraint violations separately from success.

## Real-world engineering application

Evaluate on tasks with known optimal plans and on tasks with multiple valid plans. Score plan quality with a verifier rather than string comparison, and include perturbations that invalidate the first plan.

## Implementation notes

```python
valid = execute(plan, env) and not any(violates(c) for c in constraints)
```

## Failure analysis and debugging

Rewarding a correct final state reached through a destructive path. Scoring a plan by textual similarity to one reference. Never testing what happens when a step fails.

## References and further reading

SWE-bench arXiv:2310.06770; WebArena arXiv:2307.13854.

## Experiment

Open the interactive visualisation attached to this lesson (type: `trajectory`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
