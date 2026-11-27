## Concept

Tabular methods fail when the state space is large or continuous. Deep RL replaces the table with a function approximator (usually a neural network). This lesson maps the tabular ideas you already implemented onto their deep counterparts. The mathematical implementations in this lesson are **planned** for the GPU worker; the derivations and pseudocode below are exact.

**DQN** approximates $Q(s,a;\theta)$ with a network. Two stabilising tricks:

1. **Experience replay:** sample minibatches from a buffer $D$, breaking temporal correlations.
2. **Target network:** use a slowly updated copy $\theta^-$ for the TD target.

Loss: $L(\theta) = \mathbb{E}_{(s,a,r,s')\sim D}\left[(r + \gamma \max_{a'}Q(s',a';\theta^-) - Q(s,a;\theta))^2\right]$.

**Double DQN** decouples action selection from evaluation: target $r + \gamma Q(s', \arg\max_{a'}Q(s',a';\theta); \theta^-)$, reducing overestimation bias.

**Dueling DQN** splits $Q(s,a) = V(s) + A(s,a) - \frac{1}{|\mathcal{A}|}\sum_{a'}A(s,a')$.

**Policy gradients** optimise the policy directly. The REINFORCE gradient:

$$
\nabla_\theta J(\theta) = \mathbb{E}_{\tau\sim\pi_\theta}\left[\sum_t \nabla_\theta \log \pi_\theta(a_t|s_t)\, G_t\right].
$$

Subtracting a baseline $b(s_t)$ leaves the gradient unbiased while reducing variance: $G_t - b(s_t)$. The **advantage** $A(s,a) = Q(s,a) - V(s)$ is the canonical choice, estimated in practice by GAE.

**PPO** avoids large destructive updates by clipping the probability ratio:

$$
L^{CLIP}(\theta) = \mathbb{E}_t\left[\min\left(r_t(\theta)\hat{A}_t,\ \operatorname{clip}(r_t(\theta), 1-\epsilon, 1+\epsilon)\hat{A}_t\right)\right],
\quad r_t(\theta)=\frac{\pi_\theta(a_t|s_t)}{\pi_{\theta_{old}}(a_t|s_t)}.
$$

## Interactive visual

The PPO clipping figure plots the surrogate objective against the probability ratio for a positive advantage. Beyond $1+\epsilon$, the objective flattens: further increases in probability yield no reward, preventing a single batch from destroying the policy.

## Engineering application

Which algorithm to reach for: DQN variants for discrete actions; PPO for robust general-purpose continuous control; SAC for sample-efficient continuous control with entropy regularisation; TD3 when deterministic policies are preferred. Always establish a tabular or random baseline first.

## Code (pseudocode)

```
for each iteration:
    collect trajectories with current policy
    compute advantages with GAE
    for epoch in K:
        for minibatch:
            compute clipped surrogate loss
            gradient step
```

## Experiment

Use the `ppo_clip` visual endpoint with epsilon 0.1 vs 0.3. Explain how the flat region changes and what that implies about policy update size. Neural training is not yet executable here — marked planned, not faked.

## Failure modes

- Overestimation bias in Q-learning; use Double DQN.
- Catastrophic policy collapse from a too-large PPO update.
- Entropy collapse (policy becomes deterministic too early).
- Reward scale mismatch across environments.

## References

- Mnih et al., *Human-level control through deep reinforcement learning*, Nature 518 (2015).
- Schulman et al., *Proximal Policy Optimization Algorithms*, arXiv:1707.06347.
- Schulman et al., *High-Dimensional Continuous Control Using GAE*, arXiv:1506.02438.
