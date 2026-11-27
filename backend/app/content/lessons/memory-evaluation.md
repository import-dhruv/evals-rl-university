## Concept

Memory evaluation tests whether an agent retains and correctly uses information across steps or sessions. Long-horizon tasks require both working memory and selective persistence.

## Mathematics

Measure recall of facts injected at step t and used at step t+k. Define memory accuracy as correct use / opportunities, and probe for false recall of facts never seen.

## Real-world engineering application

Use controlled injections with unique tokens, test at multiple lags, and separate in-context memory from external storage. Include distractors to test selective retention.

## Implementation notes

```python
memory_acc = correct_recall / total_opportunities
```

## Failure analysis and debugging

Counting a fact repeated verbatim as 'remembered' without using it correctly. Ignoring hallucinated memories. Testing only immediate recall.

## References and further reading

WebArena arXiv:2307.13854 on long-horizon web tasks.

## Experiment

Open the interactive visualisation attached to this lesson (type: `trajectory`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
