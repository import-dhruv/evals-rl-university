## Concept

Distributed evaluation parallelises independent cases across workers. It is useful when model inference dominates runtime, but it must not change results.

## Mathematics

Partition cases by index, keep the seed per case deterministic, and aggregate in original order. Worker count must not affect outputs; verify by comparing serial and parallel runs byte-for-byte.

## Real-world engineering application

Use a task queue with idempotent tasks keyed by case hash, cap concurrency to provider rate limits, and write partial results incrementally so a failed worker does not discard the suite.

## Implementation notes

```python
result = parallel_map(run_case, cases, seed_per_case=True)
```

## Failure analysis and debugging

Using a shared RNG across workers. Non-deterministic reduction order. Retry storms that double-count cases.

## References and further reading

Celery documentation; Ray documentation.

## Experiment

Open the interactive visualisation attached to this lesson (type: `dashboard`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
