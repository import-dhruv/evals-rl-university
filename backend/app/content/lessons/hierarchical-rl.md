## Concept

Hierarchical RL decomposes long tasks into subgoals and skills, improving exploration and credit assignment. Options and goal-conditioned policies are common formalisms.

## Mathematics

An option is (initiation set I, policy pi, termination beta). The manager selects options at a coarse timescale; the worker executes primitive actions. Temporal abstraction reduces effective horizon.

## Real-world engineering application

Design subgoals that are reachable and verifiable. Measure whether skills transfer across tasks. Compare sample efficiency against a flat policy with the same action budget.

## Implementation notes

```python
option = manager(state); action = worker(s, option)
```

## Failure analysis and debugging

Subgoals that are harder than the original task. Learning a hierarchy that collapses to one option. Ignoring termination conditions.

## References and further reading

Sutton et al., arXiv:1999.05556 on options.

## Experiment

Open the interactive visualisation attached to this lesson (type: `none`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
