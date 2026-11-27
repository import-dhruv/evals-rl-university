## Concept

Observability means the evaluation system itself is debuggable: logs, metrics, traces and run lineage are available when a number looks wrong.

## Mathematics

Emit structured logs with run_id, case_id, model version and seed. Trace a score back through scorer, judge and dataset. Monitor queue depth, cache hit rate and failure rate alongside quality metrics.

## Real-world engineering application

Adopt a canonical log schema and retain logs long enough to compare across releases. Provide a replay endpoint that re-runs one case from its recorded inputs.

## Implementation notes

```python
log.info("case scored", extra={"run_id": rid, "case_id": cid})
```

## Failure analysis and debugging

Only storing aggregate scores. Logs without identifiers, making replay impossible. Silent failures counted as successes.

## References and further reading

None — observability practice; OpenTelemetry documentation.

## Experiment

Open the interactive visualisation attached to this lesson (type: `dashboard`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
