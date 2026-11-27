## Concept

Test-time compute trades additional inference work for accuracy through longer traces, more samples and search. It is a distinct scaling axis from training compute.

## Mathematics

Track accuracy versus inference tokens or FLOPs. Under a fixed budget, compare single long traces against many short samples with best-of-N selection. The optimal allocation depends on verifier quality.

## Real-world engineering application

Report compute-matched comparisons, not just accuracy. Measure verifier accuracy separately. Include latency and cost in the evaluation report.

## Implementation notes

```python
budget = tokens_per_sample * n_samples  # report accuracy vs budget
```

## Failure analysis and debugging

Comparing methods at different compute budgets. Assuming more samples always helps when the verifier is weak. Ignoring latency constraints.

## References and further reading

Snell et al., arXiv:2408.03314; DeepSeek-R1 arXiv:2501.12948.

## Experiment

Open the interactive visualisation attached to this lesson (type: `best_of_n`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
