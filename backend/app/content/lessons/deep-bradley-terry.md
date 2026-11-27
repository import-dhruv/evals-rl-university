# Deep dive: Bradley–Terry reward modelling

## The likelihood

Given preference pairs $(x,y_w,y_l)$, define a scalar reward $r_\phi(x,y)$. The Bradley–Terry model states

$$
P(y_w\succ y_l\mid x)=\sigma\big(r_\phi(x,y_w)-r_\phi(x,y_l)\big).
$$

Minimising negative log-likelihood gives

$$
\mathcal{L}(\phi)=-\mathbb{E}\big[\log\sigma(r_w-r_l)\big]
=\mathbb{E}\big[\log(1+e^{-(r_w-r_l)})\big].
$$

Only *differences within a prompt* are identified: adding a prompt-dependent constant $c(x)$ to all rewards leaves the likelihood unchanged. Never compare raw reward magnitudes across prompts.

## Gradient derivation

Let $\Delta=r_w-r_l$ and $p=\sigma(\Delta)$. Since $\frac{d}{d\Delta}\log(1+e^{-\Delta})=p-1$,

$$
\nabla_\phi\mathcal{L}=\mathbb{E}\big[(p-1)(\nabla_\phi r_w-\nabla_\phi r_l)\big].
$$

For a linear reward $r_w=w^\top f_w$, the gradient is $(p-1)(f_w-f_l)$. Gradient ascent on likelihood moves $w$ so that chosen features score higher.

## Feature construction

For small experiments, bag-of-words or TF-IDF features over prompt+response work. Normalise each feature vector to unit length so length alone does not dominate. For production, $r_\phi$ is a transformer with a scalar head; the same loss applies.

## Calibration and evaluation

Held-out pairwise accuracy is the standard metric, but it is insufficient. Also measure:
- **Calibration error**: bin by predicted $p$ and compare to empirical preference rate.
- **Length correlation**: correlation between reward and response length after controlling for human preference.
- **OOD generalisation**: accuracy on responses from a policy not represented in training data.
- **Ensemble disagreement**: variance across reward models trained on different seeds.

## Worked example

Eight pairs, 40 token features, fit by gradient descent with learning rate 0.05. Initial loss about 0.693 (random). After 300 steps loss falls below 0.55 with pairwise accuracy 1.0 on the training pairs — but with only eight pairs this is memorisation, not evidence. Hold out at least 20% of pairs by *prompt*, not by comparison, to get an honest estimate.

## Reward scale

Because the likelihood is invariant to scaling $(r_w-r_l)$ when preferences are deterministic, reward magnitude is only weakly identified. PPO uses a fixed $\beta$ against this scale, so two reward models with identical accuracy but different scale produce very different policies. Normalise rewards per batch or calibrate against a known preference strength before policy optimisation.

## Failure modes

Label noise treated as ground truth. Position bias in the annotation UI (always showing chosen first). Training and testing on comparisons from the same prompt. Using a reward model outside the distribution of responses it was trained on. Ignoring annotator disagreement instead of modelling it.

## Experiment in this platform

Run the Bradley–Terry experiment on `pref8`, inspect final loss, pairwise accuracy and top token weights. Then run it with 10% of labels flipped and measure the accuracy drop. Explain what the learned weights reveal about superficial cues.

## References

- Bradley & Terry, *Rank Analysis of Incomplete Block Designs* (1952).
- Ouyang et al., arXiv:2203.02155.
