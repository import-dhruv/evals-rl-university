# Deep dive: deriving the RLHF objective

## The constrained problem

 RLHF starts with a reference policy $\pi_{ref}$ (usually the SFT model) and a reward model $r_\phi$. We want the best reward while staying close to the reference:

$$
\max_\pi\ \mathbb{E}_{x\sim D,\,y\sim\pi}[r_\phi(x,y)] - \beta\,\mathbb{E}_{x}\big[\mathrm{KL}(\pi(\cdot|x)\|\pi_{ref}(\cdot|x))\big].
$$

The KL term is a regulariser against reward-model errors. Without it, the optimiser drives the policy into regions where $r_\phi$ is high but true quality is low — reward hacking.

## Solving the unconstrained problem

Because the objective decomposes over prompts, fix $x$ and optimise the distribution $p(y)$. Using a Lagrange multiplier for the normalisation constraint, the variational solution is

$$
\pi^*(y|x)=\frac{1}{Z(x)}\pi_{ref}(y|x)\exp\!\left(\frac{r_\phi(x,y)}{\beta}\right),
\qquad Z(x)=\sum_y\pi_{ref}(y|x)\exp(r_\phi(x,y)/\beta).
$$

This is an exponential tilt of the reference policy. Larger $\beta$ makes the tilt gentler. Rearranging gives the **implicit reward**

$$
r_\phi(x,y)=\beta\log\frac{\pi^*(y|x)}{\pi_{ref}(y|x)}+\beta\log Z(x).
$$

The unknown partition function $Z(x)$ is constant in $y$ for a fixed prompt. This observation is the key to DPO.

## Three-stage pipeline

1. **SFT**: $\min -\sum_t\log\pi(y_t|x,y_{<t})$ on demonstrations. Produces $\pi_{ref}$.
2. **Reward modelling**: fit $r_\phi$ on preference pairs with Bradley–Terry likelihood.
3. **Policy optimisation**: optimise the KL-constrained objective, typically with PPO.

Each stage changes the data distribution seen by the next. The reward model is trained on outputs from earlier policies; if the final policy drifts too far, the reward model is extrapolating. KL control is therefore not a cosmetic hyperparameter.

## The reward–KL frontier

Sweep $\beta$ and plot held-out human win rate (or gold reward) against realised KL. The curve typically rises then falls: low $\beta$ lets exploitation dominate, high $\beta$ prevents improvement. Select $\beta$ at the peak of the *gold* curve, never the proxy. This is an empirical answer to a theoretical trade-off.

## Reward model calibration matters

If $r_\phi$ is miscalibrated — overconfident on certain styles — the exponential tilt amplifies that error. Calibrate the reward model on held-out preferences, monitor length correlations, and use an ensemble to measure disagreement. A policy that exploits a known reward-model blind spot will show rising proxy reward and falling gold reward.

## Worked example

Two responses with reference probabilities $\pi_{ref}(y_1)=0.01$, $\pi_{ref}(y_2)=0.5$, rewards $r_1=3$, $r_2=1$, $\beta=1$. Tilted weights: $0.01e^3\approx0.201$, $0.5e^1\approx1.359$. Normalised: $\pi^*(y_1)\approx0.129$, $\pi^*(y_2)\approx0.871$. A 100× difference in reference probability shrank to about 7× because the reward compensated. KL stay modest because the tilt is bounded by $\beta$.

## Failure modes

Using a moving reference policy so KL is always near zero. Optimising reward without KL until outputs degenerate. Treating absolute reward values as comparable across prompts — only differences within a prompt matter. Evaluating with the same reward model used for training.

## Experiment in this platform

Run the reward-hacking visual with gap 0.3 and 0.8. Identify the pressure at which true reward peaks and explain how a KL constraint would delay or prevent the drop. Then inspect the RLHF flow diagram in a reasoning lesson.

## References

- Ouyang et al., *Training language models to follow instructions with human feedback*, arXiv:2203.02155.
- Schulman et al., TRPO, arXiv:1502.05477.
