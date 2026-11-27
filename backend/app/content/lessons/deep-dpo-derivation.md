# Deep dive: DPO from first principles

## Starting point

Take the KL-constrained RLHF objective from the previous deep dive. Its optimal policy is

$$
\pi^*(y|x)=\frac{1}{Z(x)}\pi_{ref}(y|x)\exp(r(x,y)/\beta).
$$

Solve for the reward:

$$
r(x,y)=\beta\log\frac{\pi^*(y|x)}{\pi_{ref}(y|x)}+\beta\log Z(x).
$$

## Eliminating the partition function

For a fixed prompt $x$, $Z(x)$ does not depend on the response $y$. In a Bradley–Terry preference probability, the reward difference is

$$
r(x,y_w)-r(x,y_l)=\beta\log\frac{\pi(y_w|x)}{\pi_{ref}(y_w|x)}-\beta\log\frac{\pi(y_l|x)}{\pi_{ref}(y_l|x)},
$$

because $2\beta\log Z(x)$ cancels. This is the entire trick: the uncomputable partition function disappears from the comparison.

## The DPO loss

Substituting the implicit reward into the preference likelihood gives

$$
\mathcal{L}_{DPO}(\pi_\theta;\pi_{ref})
=-\mathbb{E}_{(x,y_w,y_l)}\left[\log\sigma\left(\beta\log\frac{\pi_\theta(y_w|x)}{\pi_{ref}(y_w|x)}-\beta\log\frac{\pi_\theta(y_l|x)}{\pi_{ref}(y_l|x)}\right)\right].
$$

No reward model, no rollouts, no value network — just a classification loss on preference pairs.

## Gradient

Let $\Delta=\beta[(\log\pi_\theta(y_w)-\log\pi_{ref}(y_w))-(\log\pi_\theta(y_l)-\log\pi_{ref}(y_l))]$ and $\sigma(-\Delta)=1-\sigma(\Delta)$. Then

$$
\nabla_\theta\mathcal{L}_{DPO}
=-\beta\,\mathbb{E}\big[\sigma(-\Delta)\big(\nabla_\theta\log\pi_\theta(y_w|x)-\nabla_\theta\log\pi_\theta(y_l|x)\big)\big].
$$

The gradient increases the probability of chosen responses and decreases that of rejected ones, weighted by how wrong the current model is. As $\sigma(-\Delta)\to0$ on correctly classified pairs, learning slows — the loss self-focuses on hard examples.

## What $\beta$ controls

$\beta$ is the inverse temperature of the implicit reward and controls deviation from the reference. Too small: the policy drifts far, often increasing length and repetition. Too large: the gradient is tiny and no learning occurs. Sweep $\beta$ on a log scale and evaluate with a *separate* judge or human audit, not the DPO loss itself.

## DPO is not RL

DPO is offline: it can only reweight the preference data it was given. It never generates new responses and never receives new feedback from a changing policy. This is its main efficiency advantage and its main limitation. Online variants address it by regenerating pairs from the current policy.

## Worked scalar example

Suppose $\log\pi_\theta(y_w)-\log\pi_{ref}(y_w)=0$ and the same for $y_l$; then $\Delta=0$ and loss is $\log 2\approx0.693$. If training raises the chosen margin to +2 and lowers the rejected margin to -2 with $\beta=0.1$, then $\Delta=0.4$, $\sigma(0.4)=0.60$, loss $\approx0.51$. Increasing $\beta$ to 0.5 gives $\Delta=2.0$, loss $\approx0.13$ — but the larger gradient also pushes the policy further from the reference.

## Failure modes

Computing reference log-probs with a different tokenizer. Ignoring that the implicit reward is defined only up to a prompt constant and comparing across prompts. Overfitting to length cues present in the preference data. Using the same judge to build preferences and evaluate the final model.

## Experiment in this platform

Run the DPO toy experiment with $\beta=0.05,0.1,0.5$. Inspect loss, margin and final accuracy. Then implement the DPO loss from scratch in the coding exercise and verify your analytic gradient against finite differences. Write an explanation of the $\beta$ trade-off.

## References

- Rafailov et al., *Direct Preference Optimization*, arXiv:2305.18290.
- Ouyang et al., arXiv:2203.02155.
