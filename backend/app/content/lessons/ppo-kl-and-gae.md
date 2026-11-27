## Concept

Classical RLHF optimises a policy against a reward model while staying close to the reference (SFT) policy. The pipeline is: SFT model $\pi_{ref}$ → collect preferences → train reward model $r_\phi$ → optimise $\pi_\theta$ with PPO.

## Mathematics

The RLHF objective:

$$
\max_{\pi_\theta}\ \mathbb{E}_{x\sim D,\,y\sim\pi_\theta}\left[r_\phi(x,y)\right] - \beta\,\mathbb{E}_x\left[\mathrm{KL}(\pi_\theta(\cdot|x)\,\|\,\pi_{ref}(\cdot|x))\right].
$$

The per-token KL is computed directly from log-probabilities:

$$
\mathrm{KL}_t = \pi_\theta(y_t|s_t)\left(\log \pi_\theta(y_t|s_t) - \log \pi_{ref}(y_t|s_t)\right).
$$

**Generalised Advantage Estimation (GAE)** reduces variance in advantage estimates:

$$
\hat{A}_t^{GAE(\gamma,\lambda)} = \sum_{l=0}^{T-t}(\gamma\lambda)^l \delta_{t+l}, \quad \delta_t = r_t + \gamma V(s_{t+1}) - V(s_t).
$$

$\lambda=0$ gives low-variance one-step TD; $\lambda=1$ gives high-variance Monte Carlo returns. Typical values are 0.95–0.97.

**PPO's clipped objective** (see the deep RL lesson) keeps each update small. Combined with a value-function loss and an entropy bonus, the total loss is $L = L^{CLIP} - c_v L^{VF} + c_e H$.

## Interactive visual

The PPO clipping visual shows the surrogate objective's flat plateau. The RLHF flow figure shows how SFT, reward model, and policy optimisation connect.

## Engineering application

Practical PPO debugging: check the KL curve (target ~a few nats per token), the clip fraction (want < ~20%), the value loss, and the reward-vs-KL scatter. A rising reward with exploding KL is the classic recipe for degenerate outputs.

## Code

```python
ratio = (logprobs_new - logprobs_old).exp()
surrogate = torch.min(ratio * advantages,
                      torch.clamp(ratio, 1 - eps, 1 + eps) * advantages)
loss = -surrogate.mean() + c_v * value_loss
```

## Experiment

Neural RLHF is **planned** until GPU workers are available. Today you can run the `reward_hacking` lab to see why the KL term exists, and inspect the clipping visual.

## Failure modes

- KL coefficient too low → reward hacking and incoherent text.
- Value model not converged → noisy advantages.
- Forgetting to use old log-probs for the ratio.
- Reward normalisation applied inconsistently between train and eval.

## References

- Schulman et al., arXiv:1707.06347 (PPO) and arXiv:1506.02438 (GAE).
- Ouyang et al., arXiv:2203.02155.
- Zheng et al., *Secrets of RLHF in Large Language Models Part I: PPO*, arXiv:2307.04964.
