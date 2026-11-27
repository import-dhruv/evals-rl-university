# Deep dive: actor-critic and generalized advantage estimation

## The actor-critic split

The actor $\pi_\theta(a|s)$ is updated by $\nabla\log\pi_\theta(a|s)A(s,a)$; the critic $V_\phi(s)$ regresses toward observed returns. The advantage $A=Q-V$ measures how much better the chosen action is than the state average. Using a learned critic reduces the variance of the policy gradient relative to Monte Carlo returns.

The combined objective is

$$
L(\theta,\phi)=-\mathbb{E}[\min(r_tA_t,\mathrm{clip}(r_t,1-\epsilon,1+\epsilon)A_t)] + c_v\mathbb{E}[(V_\phi(s_t)-\hat R_t)^2] - c_e\mathbb{E}[H(\pi_\theta)].
$$

The three terms pull in different directions: the surrogate improves policy, the value loss fits the baseline, and entropy delays collapse. Monitoring them separately is mandatory.

## TD residuals

Define the one-step residual

$$
\delta_t = r_t + \gamma V(s_{t+1}) - V(s_t).
$$

If $V$ is accurate, $\delta_t$ is an unbiased low-variance estimate of the advantage. With $\lambda=0$ advantages are one-step TD residuals — low variance, potentially biased if $V$ is wrong. With $\lambda=1$, advantages approximate Monte Carlo returns minus $V(s_t)$ — unbiased but high variance.

## GAE derivation

GAE sums discounted TD residuals over multiple steps:

$$
\hat A_t^{GAE(\gamma,\lambda)}=\sum_{l=0}^{T-t-1}(\gamma\lambda)^l\delta_{t+l}.
$$

For $\lambda=0$ this is $\delta_t$. For $\lambda=1$, telescoping gives

$$
\sum_l\gamma^l(r_{t+l}+\gamma V(s_{t+l+1})-V(s_{t+l})) = \left(\sum_l\gamma^l r_{t+l}\right)-V(s_t),
$$

the Monte Carlo advantage. Intermediate $\lambda$ interpolates. The effective horizon of the advantage estimator is $1/(1-\gamma\lambda)$, which is shorter than the return horizon $1/(1-\gamma)$.

## Efficient computation

GAE is computed backwards in one pass:

```python
adv = 0.0
for t in reversed(range(T)):
    nonterminal = 1.0 if t < T - 1 else 0.0
    adv = delta[t] + gamma * lam * nonterminal * adv
    advantages[t] = adv
returns = advantages + values[:-1]
```

Handling the terminal flag correctly is essential; bootstrapping past a terminal state overestimates value and biases advantages.

## Normalising advantages

Advantage standardisation within a minibatch reduces sensitivity to reward scale:

$$
\hat A\leftarrow \frac{\hat A-\mu_{\hat A}}{\sigma_{\hat A}+\epsilon}.
$$

This changes the policy gradient only by a scalar (if the shift is constant across the batch) and therefore leaves the optimum unchanged, but it dramatically stabilises step sizes. The shift is safe because $\mathbb{E}[\nabla\log\pi \cdot c]=0$ for constant $c$.

## Value function fitting

The value target is $\hat R_t=\hat A_t+V(s_t)$. Clip the value update to avoid a bad critic destroying the actor:

$$
L^V=\mathbb{E}\big[\max((V-\hat R)^2,\ \mathrm{clip}(V, V_{old}\pm\epsilon)-\hat R)^2\big].
$$

Track explained variance $1-\mathrm{Var}(R-V)/\mathrm{Var}(R)$; negative values mean the critic is worse than predicting the mean.

## Worked example

Three steps with rewards $r=(1,0,2)$, $\gamma=0.9$, values $V=(0,0.5,0.2)$, terminal after step 3. $\delta_0=1+0.9(0.5)-0=1.45$, $\delta_1=0+0.9(0.2)-0.5=-0.32$, $\delta_2=2+0-0.2=1.8$. With $\lambda=0.95$: $A_2=1.8$, $A_1=-0.32+0.855(1.8)=1.22$, $A_0=1.45+0.855(1.22)=2.49$. The longer horizon increases the credit assigned to the first action because a good outcome followed.

## Failure modes

Computing GAE forward instead of backward. Bootstrapping from a terminal state. Normalising advantages per token instead of per batch. Forgetting to recompute values before computing returns. Using a shared network where actor gradients corrupt critic features unexpectedly — monitor gradient norms per head.

## Experiment in this platform

Implement GAE on a short rollout and verify the $\lambda=0$ and $\lambda=1$ limits against TD error and Monte Carlo return. Run the gradient descent visual with different learning rates and relate the loss shape to the value-loss coefficient.

## References

- Schulman et al., *High-Dimensional Continuous Control Using GAE*, arXiv:1506.02438.
- Sutton & Barto, Ch.13.
