## Concept

Reasoning traces are intermediate tokens generated before an answer. They provide extra computation at inference time and can be supervised or learned from verifiable rewards.

## Mathematics

A trace z is sampled from pi(z|x), followed by answer y. Training can supervise z directly (process supervision) or only the final y (outcome supervision). Trace length affects both cost and accuracy.

## Real-world engineering application

Measure correctness and trace length together. Detect degenerate traces such as repetition or language switching. Never present a trace as a faithful explanation unless validated.

## Implementation notes

```python
correct = verifier(final_answer); if not correct: penalise
```

## Failure analysis and debugging

Assuming longer traces mean better reasoning. Optimising for trace length rather than correctness. Treating a plausible chain of thought as a causal explanation.

## References and further reading

DeepSeek-R1 arXiv:2501.12948; Wei et al., arXiv:2201.11903.

## Experiment

Open the interactive visualisation attached to this lesson (type: `rlhf_flow`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
