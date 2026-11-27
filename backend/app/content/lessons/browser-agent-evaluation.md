## Concept

Browser agent evaluation tests an agent operating a real or replica website through clicks, typing and navigation. Success is checked by inspecting application state, not by reading the agent's claim.

## Mathematics

Define a goal predicate G(s_T) over the final DOM/database state. Score = 1[G(s_T)]. Also record steps, invalid actions and recovery behaviour. Compare to a human baseline under the same interface.

## Real-world engineering application

Use self-hosted replicas for reproducibility, freeze fixture data, and validate that the goal predicate cannot be triggered by a shortcut. Log screenshots and DOM snapshots for failure analysis.

## Implementation notes

```python
success = goal_predicate(env.state)  # not agent self-report
```

## Failure analysis and debugging

Judging success from the agent's natural-language report. Environments that change between runs. Goal checks that can be satisfied by navigating to a URL directly.

## References and further reading

WebArena arXiv:2307.13854; Mind2Web (arXiv:2306.07232).

## Experiment

Open the interactive visualisation attached to this lesson (type: `trajectory`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
