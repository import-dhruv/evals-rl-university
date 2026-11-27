## Concept

A result is reproducible when another engineer can regenerate it from recorded artifacts. That requires the dataset bytes, model identifier, prompt template, decoding parameters, seed, code version and environment to be stored together.

## Mathematics

Define a run manifest M = {dataset_hash, model_id, prompt_hash, config, seed, code_commit}. Two results are comparable only when all manifest fields except the intended variable match. Hash the prompt and config as well as the data.

## Real-world engineering application

Emit a manifest automatically from your runner; never ask humans to copy it into a report. Generate reports from the manifest rather than typing numbers into slides.

## Implementation notes

```python
manifest = {
  "dataset_sha256": ds_hash,
  "model": "gpt-4o-2024-08-06",
  "prompt_sha256": prompt_hash,
  "seed": 0,
  "git_commit": commit
}
```

## Failure analysis and debugging

Omitting the seed, using a moving 'latest' model alias, or storing results in a spreadsheet detached from config. Another failure is caching model outputs without invalidating on prompt changes.

## References and further reading

None — engineering practice. This platform stores config, seed and artifacts with every experiment.

## Experiment

Open the interactive visualisation attached to this lesson (type: `dashboard`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
