## Concept

An evaluation framework separates dataset, system adapter, metric, runner and reporter. Keeping these interfaces distinct lets you swap a model without rewriting metrics, or add a metric without changing the dataset format.

## Mathematics

A run is a pure function run(case, model, metric) -> record; the aggregator combines records into metrics with uncertainty. Purity makes caching, parallelisation and replay straightforward.

## Real-world engineering application

Define a Case schema with Pydantic, a ModelAdapter protocol with predict(), and a Metric protocol with score(). Persist every record so failures can be inspected individually.

## Implementation notes

```python
class Metric:
    def score(self, prediction, reference):
        raise NotImplementedError
```

## Failure analysis and debugging

Tight coupling between model SDK and metric code. Silent exceptions that drop failing cases. Aggregates without per-case logs, making debugging impossible.

## References and further reading

This platform's labs/metrics.py is a working reference implementation.

## Experiment

Open the interactive visualisation attached to this lesson (type: `per_case_table`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
