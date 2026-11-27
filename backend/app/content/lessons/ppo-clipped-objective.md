## Concept

PPO approximates TRPO's trust region with a clipped surrogate objective that is cheap to optimise with first-order methods. It can be applied for multiple epochs on the same batch.

## Mathematics

r_t(theta)=pi_theta/pi_old. L=min(r_t A_t, clip(r_t,1-eps,1+eps) A_t). For positive advantage the objective plateaus above 1+eps; for negative advantage it plateaus below 1-eps.

## Real-world engineering application

Monitor clip fraction and KL. A clip fraction above roughly 20 percent suggests the update is too large. Keep old log-probabilities fixed during the epoch loop.

## Implementation notes

```python
ratio=(new_logp-old_logp).exp(); obj=torch.min(ratio*adv, torch.clamp(ratio,1-eps,1+eps)*adv)
```

## Failure analysis and debugging

Recomputing old log-probs from the changing policy. Advantage normalisation applied inconsistently. A value loss dominating the objective.

## References and further reading

Schulman et al., arXiv:1707.06347.

## Experiment

Open the interactive visualisation attached to this lesson (type: `ppo_clip`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
