## Concept

Online preference optimization collects new preferences on the current policy's outputs during training, avoiding the distribution shift of a fixed offline dataset.

## Mathematics

Iterate: sample from pi_k, collect or infer preferences, update to pi_{k+1}. Methods include iterative DPO, self-play with verifiers and RL with online reward models. Keep a held-out evaluation set fixed.

## Real-world engineering application

Track the reward or win rate against a frozen baseline across iterations. Stop when held-out quality plateaus or reward hacking signals appear.

## Implementation notes

```python
for k in range(K):
    pairs = collect(pi_k); pi_k = update(pi_k, pairs)
```

## Failure analysis and debugging

Using the same judge that generated training labels to evaluate final quality. Letting the policy distribution drift beyond the reward model's training support. No fixed baseline.

## References and further reading

Guo et al., arXiv:2402.03300; online DPO literature.

## Experiment

Open the interactive visualisation attached to this lesson (type: `dpo_shift`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
