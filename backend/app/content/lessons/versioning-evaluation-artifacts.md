## Concept

Datasets, prompts, scorers, model snapshots and code all change. Versioning makes a result attributable to exact artifact versions.

## Mathematics

Use content hashes for data and prompts, semantic versions for scorer and prompt templates, and git commits for code. Record all of them in the run manifest.

## Real-world engineering application

Store artifacts in immutable storage; never overwrite a version in place. When a new version ships, create a new object and update the pointer atomically.

## Implementation notes

```python
version = {"dataset": "sha256:...", "prompt": "v3.2.0", "scorer": "v1.4"}
```

## Failure analysis and debugging

Using 'latest' aliases in reports. Mutating a dataset in place after publishing results. Losing the mapping from a score to the prompt that produced it.

## References and further reading

MLflow model registry documentation; DVC documentation.

## Experiment

Open the interactive visualisation attached to this lesson (type: `dashboard`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
