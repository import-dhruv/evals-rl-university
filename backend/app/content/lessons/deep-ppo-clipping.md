# Deep dive: PPO clipping, KL and implementation

## The clipped surrogate

Let $r_t(\theta)=\frac{\pi_\theta(a_t|s_t)}{\pi_{\theta_{old}}(a_t|s_t)}$ and $\hat A_t$ an advantage estimate. PPO maximises

$$
L^{CLIP}(\theta)=\mathbb{E}_t\Big[\min\big(r_t\hat A_t,\ \mathrm{clip}(r_t,1-\epsilon,1+\epsilon)\hat A_t\big)\Big].
$$

For $\hat A_t>0$, increasing $r_t$ above $1+\epsilon$ gives no further reward: the objective plateaus. For $\hat A_t<0$, decreasing $r_t$ below $1-\epsilon$ gives no further reward. This asymmetric penalty discourages updates that would make a good action much more likely or a bad action much less likely on a single batch.

## Geometry of the objective

Plot $L$ against $r$ for fixed advantage. For $A>0$: the unclipped line rises through $r=1$; the clipped branch caps at $(1+\epsilon)A$. The min is the lower envelope, so the objective is flat beyond $1+\epsilon$. For $A<0$ the analogous flat region is below $1-\epsilon$. The flat region means gradient is zero there — PPO does not push further even if the batch strongly prefers it.

## Relationship to trust regions

TRPO constrains $\mathbb{E}[\mathrm{KL}(\pi_{old}\|\pi_{new})]\le\delta$ via a second-order solve. PPO's clip is a first-order approximation: it penalises large ratios directly rather than constraining the full distribution. For small ratios, KL is approximately $\frac12(r-1)^2$, so clipping at $\epsilon$ roughly bounds the per-token divergence at $O(\epsilon^2)$. It is cheaper but less principled.

## Ratio computation in log space

Always compute ratios as $\exp(\log\pi_\theta-\log\pi_{old})$ using log-probabilities from the *frozen* old policy captured at rollout time. Recomputing old log-probs after the first gradient step destroys the trust region. Use a stable log-softmax and clamp the exponent if necessary.

## Total loss and diagnostics

$$
L = -L^{CLIP} + c_v L^{VF} - c_e H.
$$

Monitor:
- **Reward** and **gold eval** (they can diverge).
- **KL per token** to reference and to old policy.
- **Clip fraction**: fraction of tokens where clipping binds. Sustained values above ~20% suggest too-large updates or too many epochs.
- **Value loss** and explained variance.
- **Entropy**: falling to zero means deterministic policy and lost exploration.

## Worked example

$\epsilon=0.2$, $\hat A=1$. At $r=1.0$, objective = 1. At $r=1.2$, objective = 1.2. At $r=1.5$, unclipped = 1.5 but clipped = 1.2, so min = 1.2 and gradient is zero. For $A=-1$ at $r=0.5$: unclipped = -0.5, clipped = -0.8, min = -0.8; the objective is flat below $r=0.8$. These plateaus are what keep a single minibatch from wrecking the policy.

## Implementation checklist

1. Collect rollouts with the old policy; store log-probs, values, rewards, dones.
2. Compute advantages with GAE in reverse order.
3. Normalise advantages within the batch.
4. Optimise for a small number of epochs with minibatches, keeping old log-probs fixed.
5. Log KL, clip fraction, entropy and value diagnostics per step.
6. Stop or reduce the learning rate when KL exceeds the target.

## Failure modes

Using the current policy's log-prob as the denominator. Too many optimisation epochs on one rollout. Reward normalisation applied only during training. Value loss dominating so the actor barely changes. For language models, using sequence-level rather than token-level ratios — the objective must be per token.

## Experiment in this platform

Open the PPO clipping visual and sweep $\epsilon$ from 0.05 to 0.4. Describe how the plateau widens and what that implies about update size. Then run the clipping objective exercise to verify the min/clip algebra.

## References

- Schulman et al., *Proximal Policy Optimization Algorithms*, arXiv:1707.06347.
- Schulman et al., *TRPO*, arXiv:1502.05477.
