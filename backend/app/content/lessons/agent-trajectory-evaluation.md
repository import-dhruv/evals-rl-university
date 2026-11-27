## Concept

Trajectory evaluation inspects the full sequence of states, actions and observations, not just the final outcome. It reveals inefficient, unsafe or lucky paths that outcome-only scoring misses.

## Mathematics

A trajectory tau = (s_0,a_0,o_1,...,s_T). Derive metrics: length, retries, invalid actions, forbidden-state visits, and recovery rate after failure. Aggregate with cost-weighted success.

## Real-world engineering application

Store trajectories in a replayable format with environment seeds. Annotate a sample for process quality and correlate process metrics with human judgments.

## Implementation notes

```python
recovery = failures_recovered / failures_encountered
```

## Failure analysis and debugging

Treating all successful trajectories as equivalent. Ignoring destructive intermediate actions. Losing observations so a failure cannot be diagnosed.

## References and further reading

SWE-bench arXiv:2310.06770; AgentBench arXiv:2308.03688.

## Experiment

Open the interactive visualisation attached to this lesson (type: `trajectory`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
