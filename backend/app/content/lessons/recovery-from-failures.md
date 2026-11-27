## Concept

Recovery measures how an agent responds when a tool fails, an action is invalid or the environment changes. Robust agents diagnose, adapt and continue; brittle agents repeat the failing action.

## Mathematics

Define failure events F and recovery within k steps R_k. Recovery rate = |F recovered within k| / |F|. Also measure wasted steps and whether the final task still succeeds.

## Real-world engineering application

Inject deterministic failures (timeouts, permission errors, malformed results) at controlled points. Require the trajectory to show a changed plan after failure, not merely eventual success by retrying.

## Implementation notes

```python
recovered = any(action changes after failure and goal reached)
```

## Failure analysis and debugging

Treating infinite retry as recovery. Injecting failures only at the first step. Ignoring recovery cost, which can make a robust agent worse in practice.

## References and further reading

AgentBench arXiv:2308.03688; SWE-bench arXiv:2310.06770.

## Experiment

Open the interactive visualisation attached to this lesson (type: `trajectory`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
