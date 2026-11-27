## Concept

Benchmark design turns a capability claim into a measurable task distribution. Good benchmarks are valid (they measure the claimed capability), reliable (stable under repetition) and discriminative (models differ meaningfully).

## Mathematics

Start with a construct definition, then operationalise it as tasks with scoring rules. Estimate reliability with split-half correlation and discrimination with item response theory. Report both, not just headline scores.

## Real-world engineering application

Write a dataset card before collecting data: intended use, out-of-scope use, provenance, licensing, and known limitations. Run baselines including random and human performance before release.

## Implementation notes

```python
construct = "multi-step tool use under tool failure"
# every task must probe this, not general chat quality
```

## Failure analysis and debugging

Defining the benchmark by whichever data is convenient. No baseline, so scores cannot be interpreted. Changing the task definition after seeing model results.

## References and further reading

HELM arXiv:2211.09110; SWE-bench arXiv:2310.06770.

## Experiment

Open the interactive visualisation attached to this lesson (type: `per_case_table`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
