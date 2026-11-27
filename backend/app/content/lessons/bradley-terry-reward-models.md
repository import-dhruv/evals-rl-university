## Concept

Human feedback is usually collected as pairwise preferences: given a prompt and two responses, a annotator picks the better one. A **reward model** turns those comparisons into a scalar score for any response, which can then be used as an optimisation target.

## Mathematics

The Bradley–Terry model assumes

$$
P(y_w \succ y_l \mid x) = \sigma\left(r_\phi(x, y_w) - r_\phi(x, y_l)\right),
$$

with $\sigma(z)=1/(1+e^{-z})$. Minimising negative log-likelihood over pairs:

$$
\mathcal{L}_{RM}(\phi) = -\mathbb{E}_{(x,y_w,y_l)}\left[\log \sigma(r_\phi(x,y_w) - r_\phi(x,y_l))\right].
$$

The gradient with respect to a linear reward $r_\phi = w^\top f$ is

$$
\nabla_w \mathcal{L} = \mathbb{E}\left[(\sigma(\Delta) - 1)(f_w - f_l)\right], \quad \Delta = w^\top(f_w - f_l).
$$

**Inter-annotator agreement** matters: if humans disagree at rate 30%, a reward model's ceiling is correspondingly limited. Measure agreement before collecting more data.

## Interactive visual

The preference visual plots the training loss and pairwise accuracy as the reward model learns to separate chosen from rejected responses on the `pref8` dataset. The weights artifact shows which tokens drove the preference.

## Engineering application

Reward models are evaluated on held-out preference pairs (accuracy) and on their downstream effect (does optimising against them improve human ratings?). Held-out accuracy alone does not guarantee good downstream behaviour — reward models exploit shortcuts.

## Code

```python
import numpy as np
logits = diff @ w
probs = 1 / (1 + np.exp(-logits))
grad = diff.T @ (probs - 1) / len(diff)
w -= lr * grad
```

## Experiment

Implement the Bradley–Terry probability in the exercise. Then run the `bradley_terry` experiment and inspect final loss, pairwise accuracy, and the top token weights. Ask: are the learned weights sensible, or is the model latching onto superficial cues?

## Failure modes

- Label noise and annotator disagreement treated as ground truth.
- Position bias in the annotation UI (always showing the preferred response first).
- Reward model overfitting to length or formatting.
- Distribution shift: the policy produces responses unlike the preference data.

## References

- Bradley & Terry, *Rank Analysis of Incomplete Block Designs* (1952).
- Ouyang et al., arXiv:2203.02155.
- Christianson et al., *Human Feedback in AI* (2024).
