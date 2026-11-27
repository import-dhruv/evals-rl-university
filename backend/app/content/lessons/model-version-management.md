## Concept

A model identifier must point to immutable weights. 'gpt-latest' or 'our-model' aliases break reproducibility when the underlying model changes.

## Mathematics

Record model_id, weights hash, tokenizer hash and serving configuration. When comparing models, treat the exact tuple as one arm of the experiment.

## Real-world engineering application

Pin model versions in evaluation configs, keep old versions available for replay, and log provider response IDs where available.

## Implementation notes

```python
model_ref = {"id": "model-v3", "weights_sha": "...", "tokenizer_sha": "..."}
```

## Failure analysis and debugging

Evaluating a moving alias and attributing a change to your prompt. Losing the old checkpoint after a deployment. Mixing tokenizer versions between training and eval.

## References and further reading

MLflow model registry; Hugging Face Hub revision documentation.

## Experiment

Open the interactive visualisation attached to this lesson (type: `dashboard`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
