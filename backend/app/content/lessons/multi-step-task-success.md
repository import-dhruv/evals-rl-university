## Concept

Multi-step task success measures completion of tasks requiring several dependent actions. It is the product of per-step success and therefore drops sharply with horizon length.

## Mathematics

If each of L steps succeeds with probability q, end-to-end success is q^L. Estimate q from trajectory logs and report both q and q^L. Confidence intervals must account for correlation between steps.

## Real-world engineering application

 instrument every step, record the first failure, and cluster failures by cause. Use seeded environments so a failure can be replayed. Report success separately by horizon bucket.

## Implementation notes

```python
p_success = math.prod(step_success_rates)
```

## Failure analysis and debugging

Reporting per-step success as if it were task success. Ignoring correlated failures. Using tasks that can be solved in one lucky action.

## References and further reading

AgentBench arXiv:2308.03688; WebArena arXiv:2307.13854.

## Experiment

Open the interactive visualisation attached to this lesson (type: `trajectory`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
