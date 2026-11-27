## Concept

A deterministic test asserts one exact output for one exact input. An AI system samples from a distribution, so a single run cannot establish correctness; we test a distribution of behaviours instead. The unit of evidence becomes a score over many cases and seeds, not a single equality assertion.

## Mathematics

For input x and model pi, the output Y is a random variable. A property test checks E[quality(Y, y*)] >= threshold, and the estimate has standard error sqrt(Var/n). Repeating with the same seed gives reproducibility; repeating with new seeds estimates generalisation across model randomness.

## Real-world engineering application

Store the seed, decoding parameters (temperature, top_p, max_tokens), model version and prompt template with every result. Use property-based assertions such as 'the response must contain a valid JSON object' rather than exact string equality for open-ended tasks.

## Implementation notes

```python
def check(resp):
    return resp.startswith('{') and '"answer"' in resp

scores = [check(model(prompt, seed=s)) for s in range(20)]
assert sum(scores) / len(scores) >= 0.9
```

## Failure analysis and debugging

Teams write one golden output and declare a model 'fixed' when it matches. This conflates stochastic variation with regressions, and it breaks as soon as temperature or model version changes. Another failure is testing only one seed and treating the result as a law.

## References and further reading

None — engineering practice. See the evaluation overview lesson and the benchmark lab in this platform.

## Experiment

Open the interactive visualisation attached to this lesson (type: `confidence_intervals`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
