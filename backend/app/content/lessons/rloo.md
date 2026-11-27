## Concept

RLOO estimates a baseline for each sample from the mean reward of the other samples in the group. It is a simple, unbiased way to reduce policy-gradient variance without a value network.

## Mathematics

For G samples, baseline_i = (sum_j r_j - r_i)/(G-1); advantage_i = r_i - baseline_i. This avoids using a sample's own reward in its baseline.

## Real-world engineering application

Implement RLOO as a baseline for GRPO comparisons. It needs multiple samples per prompt, so report compute cost along with sample efficiency.

## Implementation notes

```python
baseline_i = (sum(r)-r_i)/(G-1); adv_i = r_i-baseline_i
```

## Failure analysis and debugging

Using the full group mean including the sample itself, which biases the advantage. Small groups giving noisy baselines. Ignoring sampling cost.

## References and further reading

Ahmadian et al., arXiv:2402.14740.

## Experiment

Open the interactive visualisation attached to this lesson (type: `dpo_shift`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
