## Concept

GRPO training sample groups of completions per prompt, scores them with verifiable rewards, and optimises group-relative advantages. It avoids a value network, reducing memory for long reasoning traces.

## Mathematics

Workflow: sample G outputs, compute rewards, normalise within group, compute clipped policy objective plus KL to reference, update. Skip groups with zero reward variance. Profile memory and throughput.

## Real-world engineering application

Start with short traces and a small group size, then scale. Log reward, entropy, length, KL and clip fraction. Compare against rejection sampling baseline.

## Implementation notes

```python
if rewards.std() > 0: loss = clipped_objective(ratio, advantages) + beta*kl
```

## Failure analysis and debugging

All-correct or all-wrong groups wasting compute. Reward definition that favours longer traces. Ignoring KL growth.

## References and further reading

Shao et al., arXiv:2402.03300.

## Experiment

Open the interactive visualisation attached to this lesson (type: `reward_hacking`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
