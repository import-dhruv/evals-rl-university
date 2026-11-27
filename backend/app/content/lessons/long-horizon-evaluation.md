## Concept

Long-horizon tasks require maintaining goals over many steps. Evaluation must account for compounding error, memory decay and cost, not merely final success.

## Mathematics

With L steps, even high per-step reliability q gives success q^L. Estimate q by step-level annotations and compare against observed end-to-end success. Cost-weighted success = success / (steps * cost_per_step).

## Real-world engineering application

Bucket tasks by horizon length and report success, steps and cost per bucket. Seed the environment and checkpoint state so long failures can be replayed from the failing step.

## Implementation notes

```python
p = q ** L
```

## Failure analysis and debugging

Reporting average success across horizons, which hides collapse at long horizons. Ignoring the possibility of shortcut solutions. Using too few episodes to estimate low rates.

## References and further reading

WebArena arXiv:2307.13854; AgentBench arXiv:2308.03688.

## Experiment

Open the interactive visualisation attached to this lesson (type: `trajectory`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
