## Concept

PPO for language models optimises token-level log-probabilities against a reward model while constraining drift from the reference policy. It is the workhorse of classical RLHF.

## Mathematics

Objective per token: min(ratio * A, clip(ratio,1-eps,1+eps) * A) - beta KL_t + value loss. Advantages are usually computed with GAE over a value network. Ratios use old log-probs frozen at rollout time.

## Real-world engineering application

Monitor reward, KL, clip fraction, value loss and response length together. Use a small number of optimisation epochs per rollout batch.

## Implementation notes

```python
ratio = (logp_new - logp_old).exp(); loss = -min(ratio*A, ratio.clamp(1-eps,1+eps)*A).mean()
```

## Failure analysis and debugging

Recomputing old log-probs after updating the policy. KL spike leading to degenerate outputs. Reward normalisation applied inconsistently between rollout and optimisation.

## References and further reading

Schulman et al. arXiv:1707.06347; Ouyang et al. arXiv:2203.02155.

## Experiment

Open the interactive visualisation attached to this lesson (type: `ppo_clip`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
