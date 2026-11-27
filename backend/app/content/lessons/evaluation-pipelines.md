## Concept

An evaluation pipeline is a deterministic sequence: load dataset version, run model adapter, compute metrics, persist records, compare to baseline. Treating it as code rather than a manual script is what makes results repeatable.

## Mathematics

Define stages as pure transformations with typed inputs and outputs. Cache by content hash of (dataset, prompt, model, config, seed). A change to any input invalidates the cache entry.

## Real-world engineering application

Use a DAG orchestrator for large suites, store manifests with every stage output, and make re-running a past result a single command.

## Implementation notes

```python
key = sha256(dataset_hash + prompt_hash + model_id + config_json + str(seed))
```

## Failure analysis and debugging

Manual steps between stages, caches that ignore prompt changes, and pipelines that overwrite previous results instead of versioning them.

## References and further reading

MLflow and Weights & Biases documentation; this platform's experiment store.

## Experiment

Open the interactive visualisation attached to this lesson (type: `dashboard`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
