# Deep dive: the DPO algorithm family

## Why variants exist

DPO's logistic loss pushes the rejected probability toward zero indefinitely. With noisy preferences or a long training run, this overfits. Variants change the loss shape, the reward definition, or the need for a reference model. Understanding each variant's objective tells you when to use it.

## IPO: squared margin target

IPO replaces $-\log\sigma(\Delta)$ with

$$
\mathcal{L}_{IPO}=\mathbb{E}\left[\left(\Delta-\frac{1}{2\beta}\right)^2\right].
$$

The quadratic loss has a finite optimum at a target margin rather than pushing forever. It is more robust to label noise but can underfit when preferences are strong. Tune $\beta$ together with the target margin.

## KTO: unary feedback

KTO works with desirable/undesirable labels on single responses rather than pairs. Its objective is

$$
\mathcal{L}_{KTO}=\mathbb{E}_{y\in D}[-\log\sigma(v(y)-z_0)]+\mathbb{E}_{y\notin D}[-\log\sigma(z_0-v(y))],
$$

where $v$ is an implicit value relative to a reference point $z_0$. It is useful when pairwise labels are unavailable, but converting pairs to unary labels discards relative information and requires recalibrating $z_0$.

## ORPO: single-stage SFT + preference

ORPO adds an odds-ratio penalty to the SFT loss:

$$
\mathcal{L}_{ORPO}=\mathcal{L}_{SFT}+\lambda\,\mathcal{L}_{OR},\qquad
\mathcal{L}_{OR}=-\log\sigma\left(\log\frac{\mathrm{odds}(y_w|x)}{\mathrm{odds}(y_l|x)}\right).
$$

No reference model is needed, saving memory. The trade-off is that the KL constraint is implicit rather than explicit — drift must be monitored with evaluation, not with a computable KL term.

## SimPO: length-normalised reward

SimPO defines the implicit reward as the *average* log-probability:

$$
r(x,y)=\frac{\beta}{|y|}\sum_t\log\pi_\theta(y_t|x,y_{<t}),
$$

and optimises $-\log\sigma(r_w-r_l-\gamma)$. Length normalisation reduces DPO's tendency to favour verbose responses. The target margin $\gamma$ replaces the reference model's role; tune both $\beta$ and $\gamma$.

## Comparison table

| Method | Needs reference | Needs pairs | Main knob | Failure mode |
|---|---|---|---|---|
| DPO | yes | yes | $\beta$ | verbosity, overfit |
| IPO | yes | yes | $\beta$, target | underfit |
| KTO | yes | no (unary) | $z_0$ | label conversion loss |
| ORPO | no | yes | $\lambda$ | unconstrained drift |
| SimPO | no | yes | $\beta,\gamma$ | margin miscalibration |

## Engineering protocol

1. Freeze one preference dataset and one base model for all methods.
2. Sweep each method's knobs over the same range of computational budget.
3. Evaluate with a human audit or a judge from a different family — never the training signal.
4. Report win rate, response length, KL to base and evaluation loss.
5. Only then claim one method is better.

## Failure modes

Comparing methods at different $\beta$ scales. Using the same evaluator that produced training labels. Ignoring that all offline methods inherit the preference dataset's blind spots. Assuming removing the reference model removes the need for regularisation.

## Experiment in this platform

Implement the DPO loss exercise, then run the DPO toy lab at several $\beta$ values. For each variant, write a short note predicting how its loss curve would differ from DPO's and why. The derivation lessons give the exact objectives to reason from.

## References

- Rafailov et al., arXiv:2305.18290 (DPO).
- Azar et al., arXiv:2310.12036 (IPO).
- Ethayarajh et al., arXiv:2402.01306 (KTO).
- Hong et al., arXiv:2403.07691 (ORPO).
- Meng et al., arXiv:2405.14734 (SimPO).
