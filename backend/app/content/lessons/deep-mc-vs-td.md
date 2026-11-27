# Deep dive: Monte Carlo vs temporal difference

## Two targets for the same value

Monte Carlo uses the observed return $G_t=\sum_{k=0}^{T-t-1}\gamma^k r_{t+k+1}$ as an unbiased target:

$$
V(s)\leftarrow V(s)+\alpha(G_t-V(s)).
$$

TD(0) replaces the unknown remainder with the current estimate:

$$
V(s)\leftarrow V(s)+\alpha(r_{t+1}+\gamma V(s_{t+1})-V(s)).
$$

Both are instances of stochastic approximation toward a fixed point, but the noise properties differ radically.

## Bias–variance decomposition

Define the TD target $Y^{TD}=r+\gamma V(s')$ and MC target $Y^{MC}=G$. If $V$ is wrong, $Y^{TD}$ is biased; as $V\to V^\pi$ the bias vanishes (with linear function approximation it converges to a different point, the projected Bellman fixed point). MC is unbiased for any $V$ but has variance $\operatorname{Var}(G)$, which grows with horizon and reward noise. TD has much lower variance because it replaces a long stochastic sum with one transition plus a learned estimate.

For a horizon-$L$ task with per-step reward variance $\sigma^2$, $\operatorname{Var}(G)\approx\sigma^2(1-\gamma^{2L})/(1-\gamma^2)$, which diverges as $\gamma\to1$. TD avoids this blow-up at the price of bootstrap bias.

## First-visit vs every-visit

First-visit MC uses only the first occurrence of $s$ in an episode; every-visit MC uses all occurrences. Both are unbiased for $V^\pi$ in episodic tasks, but their variances differ and they converge at different rates. Mixing the two conventions in one codebase is a subtle source of irreproducible results — record which you used.

## Eligibility traces as interpolation

TD($\lambda$) updates every visited state with an eligibility trace $e_t(s)=\gamma\lambda e_{t-1}(s)+\mathbb{1}[s_t=s]$:

$$
V(s)\leftarrow V(s)+\alpha\delta_t e_t(s),\qquad \delta_t=r_{t+1}+\gamma V(s_{t+1})-V(s_t).
$$

$\lambda=0$ recovers TD(0); $\lambda=1$ approaches MC for episodic tasks. Increasing $\lambda$ reduces bias but raises variance, so the optimal $\alpha$ typically decreases with $\lambda$.

## Off-policy corrections

Sampling actions from a behaviour policy $b$ while evaluating target $\pi$ requires importance ratios $\rho_t=\pi(a_t|s_t)/b(a_t|s_t)$. The product of ratios over a trajectory has variance growing exponentially with horizon. Weighted importance sampling replaces the product with a normalised ratio, reducing variance at the cost of bias. This is why practical off-policy deep RL uses replay plus relatively short targets rather than full importance-weighted returns.

## Worked example

A 10-step episodic task, $\gamma=0.99$, per-step reward noise $\sigma=1$. MC return variance is roughly $(1-0.99^{20})/(1-0.9801)\approx49.7$. A TD target has variance about 1 plus the variance of $\gamma V(s')$; once $V$ is reasonably accurate this is far below 49.7. With 100 episodes, MC standard error of the mean is about 0.7 while TD's is much smaller — which is why TD learns faster on long horizons.

## Failure modes

Updating from incomplete episodes with MC. Bootstrapping from a terminal state as if it had a successor. Using an unnormalised importance product over long trajectories. Assuming MC is always unbiased when function approximation and non-stationary policies are involved.

## Experiment in this platform

Implement `monte_carlo_mean` in the coding exercise. Then run Q-learning and SARSA with identical seeds and compare learning curves; both are TD methods, but the on-policy/off-policy target difference is visible. Add a value-iteration baseline to see the model-based optimum.

## References

- Sutton & Barto, Ch.5–7.
- Precup, Sutton & Singh, *Eligibility Traces for Off-Policy Policy Evaluation* (2000).
