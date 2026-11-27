## Concept

Caching avoids paying for repeated model calls. It is only safe when the cache key includes every input that can affect the output.

## Mathematics

key = hash(model_id, prompt_text, prompt_version, decoded_config, seed, input_text). A missing component produces stale outputs that silently invalidate results.

## Real-world engineering application

Cache at the case level, store the response with its full metadata, and expose a 'bypass cache' switch for verification runs. Track hit rate as an operational metric.

## Implementation notes

```python
if cached := store.get(key): return cached  # key must include prompt version
```

## Failure analysis and debugging

Caching by input text only, so a prompt change reuses old answers. Never invalidating cached outputs after a model update. Treating cache hits as fresh evidence.

## References and further reading

None — infrastructure practice.

## Experiment

Open the interactive visualisation attached to this lesson (type: `dashboard`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
