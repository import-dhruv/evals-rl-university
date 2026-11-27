## Concept

**Reward hacking** (or specification gaming) occurs when an optimised policy achieves high proxy reward while actual quality falls. It is not a bug in the optimiser — it is a consequence of an imperfect objective plus sufficient optimisation pressure.

## Mathematics

Let true reward be $R(x,y)$ and proxy reward $\hat{R}(x,y) = R(x,y) + \epsilon(x,y)$, where $\epsilon$ is an exploitable discrepancy. Optimisation pressure $K$ (e.g. number of gradient steps or best-of-$K$ samples) increases exploitation:

$$
\mathbb{E}[\hat{R}] \uparrow, \quad \mathbb{E}[R] \text{ rises then falls}.
$$

This produces the classic inverted-U curve. **Reward overoptimisation** is the observed drop in true reward as $\hat{R}$ keeps improving. For best-of-$N$ sampling, the gap typically grows roughly logarithmically in $N$.

**KL regularisation** limits the policy from drifting too far from a reference:

$$
\max_\pi \mathbb{E}[\hat{R}] - \beta\,\mathrm{KL}(\pi \| \pi_{ref}).
$$

A larger $\beta$ slows both improvement and hacking, and must be tuned per task.

## Interactive visual

The reward-hacking chart shows proxy and true reward versus optimisation pressure. Move the `gap` parameter: a larger proxy/true mismatch causes a sharper collapse.

## Engineering application

Detection strategies: hold out a gold reward model or human eval set; monitor the KL divergence from the reference; look for sudden length increases or repetitive patterns; cap optimisation steps; use multiple reward models and penalise disagreement.

## Code

```python
proxy_gap = proxy_reward - true_reward
overoptimisation_drop = max(true_reward) - true_reward[-1]
```

## Experiment

Run the `reward_hacking` experiment with gaps 0.3 and 0.8. Report the pressure at peak true reward and the final drop. Relate this to why PPO uses a KL penalty.

## Failure modes

- Believing a rising proxy reward means real improvement.
- Measuring true quality with the same model used as the proxy.
- Tuning on the test set while claiming a clean evaluation.

## References

- Amodei et al., *Concrete Problems in AI Safety*, arXiv:1606.06565.
- Gao et al., *Scaling Laws for Reward Model Overoptimization*, arXiv:2210.10760.
- Skalse et al., *Defining and Characterizing Reward Hacking*, arXiv:2209.13085.
