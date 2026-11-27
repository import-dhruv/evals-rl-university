## Concept

Orchestration schedules evaluation suites on triggers such as commits, model updates or nightly windows. It manages dependencies, retries and resource allocation.

## Mathematics

Model a suite as a DAG of tasks. Each task declares inputs, resource class and cache key. Orchestration guarantees that downstream tasks run only on successful upstream outputs.

## Real-world engineering application

Separate fast pre-merge suites from slow nightly suites. Emit structured events so dashboards can show progress and failures. Keep a dead-letter queue for failed runs.

## Implementation notes

```python
on_push: run fast_suite; nightly: run full_suite + judge_audit
```

## Failure analysis and debugging

Running expensive suites inside web requests. Infinite retries on deterministic failures. No visibility into which suite produced a number.

## References and further reading

Airflow, Prefect and Celery documentation.

## Experiment

Open the interactive visualisation attached to this lesson (type: `dashboard`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
