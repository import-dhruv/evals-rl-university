## Concept

Direct Preference Optimization (DPO) removes the explicit reward model and RL loop. It exploits an analytical mapping between the optimal policy and its implicit reward, turning preference learning into a simple classification loss on preference pairs.

## Mathematics

Starting from the KL-constrained RLHF objective, the optimal policy satisfies

$$
\pi^*(y|x) = \frac{1}{Z(x)}\pi_{ref}(y|x)\exp\left(\frac{1}{\beta}r(x,y)\right).
$$

Solving for the reward and substituting into the Bradley–Terry likelihood gives the **DPO loss**:

$$
\mathcal{L}_{DPO}(\pi_\theta;\pi_{ref}) = -\mathbb{E}_{(x,y_w,y_l)}\left[\log\sigma\left(\beta\log\frac{\pi_\theta(y_w|x)}{\pi_{ref}(y_w|x)} - \beta\log\frac{\pi_\theta(y_l|x)}{\pi_{ref}(y_l|x)}\right)\right].
$$

The gradient increases the implicit reward margin for chosen responses and decreases it for rejected ones:

$$
\nabla_\theta \mathcal{L}_{DPO} = -\beta\,\mathbb{E}\left[\sigma(-\Delta)\left(\nabla_\theta\log\pi_\theta(y_w|x) - \nabla_\theta\log\pi_\theta(y_l|x)\right)\right],
$$

where $\Delta = \beta\log\frac{\pi_\theta(y_w|x)}{\pi_{ref}(y_w|x)} - \beta\log\frac{\pi_\theta(y_l|x)}{\pi_{ref}(y_l|x)}$.

**Interpretation:** DPO is a contrastive objective with an implicit KL constraint controlled by $\beta$. Larger $\beta$ means stronger conservatism relative to the reference.

## Interactive visual

The DPO visual plots the loss and margin over training. A healthy run has falling loss and a margin that becomes positive and stabilises; a failing run pushes the rejected probability to zero and diverges.

## Engineering application

DPO is far simpler to implement than PPO: no reward model, no value network, no rollout generation in the loop. But it is offline — it only learns from the fixed preference dataset, and can overfit to superficial features such as response length. Online variants (iterative DPO, GRPO) address this.

## Code

```python
delta = beta * ((logp_chosen - ref_chosen) - (logp_rejected - ref_rejected))
loss = -math.log(sigmoid(delta))
```

## Experiment

Implement the DPO loss in the exercise. Then run the `dpo_toy` experiment with beta 0.05, 0.1, and 0.5 and compare final margins. Explain the role of beta in your written reflection.

## Failure modes

- Beta too small → the policy drifts far from the reference.
- Beta too large → almost no learning.
- Reference and policy log-probs computed with different tokenisations.
- DPO's implicit reward is only defined up to a per-prompt constant; comparing absolute rewards across prompts is invalid.

## References

- Rafailov et al., *Direct Preference Optimization*, arXiv:2305.18290.
- Azar et al., *A General Theoretical Paradigm to Understand Learning from Human Preferences*, arXiv:2310.12036 (IPO).
Ethics note: preference optimisation amplifies the biases present in the preference data.
