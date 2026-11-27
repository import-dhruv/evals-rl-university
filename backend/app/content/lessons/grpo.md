## Concept

GRPO removes the value network by estimating advantages from a group of completions to the same prompt. It is the standard algorithm for reasoning-model training.

## Mathematics

Sample G outputs, score them with verifiable or model rewards, then A_i = (r_i - mean(r)) / (std(r)+eps). Optimise a clipped ratio objective with a KL term to the reference.

## Real-world engineering application

Use group sizes that give non-zero reward variance; skip groups where all rewards are equal. Monitor reward std and clip fraction. Compare memory usage against PPO.

## Implementation notes

```python
adv = (rewards - rewards.mean()) / (rewards.std()+1e-8)
```

## Failure analysis and debugging

Zero-variance groups producing zero gradient. Reward scale differences across prompts. Assuming GRPO removes the need for reward quality.

## References and further reading

Shao et al., arXiv:2402.03300; DeepSeek-R1 arXiv:2501.12948.

## Experiment

Open the interactive visualisation attached to this lesson (type: `reward_hacking`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
