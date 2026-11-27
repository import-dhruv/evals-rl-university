## Concept

Production dataset management covers ingestion, validation, versioning, access control and retention. It is the foundation of trustworthy evaluation.

## Mathematics

Define a schema and enforce it on ingestion. Compute checksums, track lineage from source to split, and validate distribution drift between versions before adopting a new dataset.

## Real-world engineering application

Store datasets in object storage with signed URLs, keep a registry of versions, and require approval before promoting a dev dataset to production.

## Implementation notes

```python
assert validate_schema(items).valid and checksum(items) == recorded_hash
```

## Failure analysis and debugging

Overwriting a dataset used by published results. No lineage, so a bad batch cannot be traced. Ignoring PII and licensing constraints.

## References and further reading

DVC and lakeFS documentation.

## Experiment

Open the interactive visualisation attached to this lesson (type: `per_case_table`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
