## Concept

Reasoning models are trained with **verifiable rewards**: instead of asking a judge whether a chain of thought is good, you check whether the final answer is correct using a symbolic verifier (math checker, unit tests, exact answer match). This removes reward-model noise and hacking opportunities.

Two supervision styles:

- **Outcome supervision (ORM):** reward only the final answer.
- **Process supervision (PRM):** reward each correct reasoning step; needs step-level labels but gives denser feedback.

## Mathematics

GRPO (Group Relative Policy Optimization) removes the value network. For each prompt, sample a group of $G$ completions $\{y_1,\dots,y_G\}$, score them with verifiable rewards $\{r_1,\dots,r_G\}$, and normalise within the group:

$$
\hat{A}_i = \frac{r_i - \operatorname{mean}(\mathbf{r})}{\operatorname{std}(\mathbf{r})}.
$$

The policy objective mirrors PPO's clipped surrogate but uses these group-relative advantages:

$$
J_{GRPO} = \mathbb{E}\left[\frac{1}{G}\sum_{i=1}^{G}\min\left(\frac{\pi_\theta(y_i|x)}{\pi_{old}(y_i|x)}\hat{A}_i,\ \operatorname{clip}(\cdot,1-\epsilon,1+\epsilon)\hat{A}_i\right) - \beta\,\mathrm{KL}(\pi_\theta\|\pi_{ref})\right].
$$

Because the baseline is the group mean (not a learned value function), memory drops substantially — a key reason GRPO works for large reasoning models.

**Test-time compute:** sampling $k$ solutions and selecting by verifier gives pass@$k$:

$$
\text{pass@}k = 1 - \frac{\binom{N-k_c}{k}}{\binom{N}{k}},
$$

where $N$ is total samples and $k_c$ correct ones. This is a measurable scaling law, not a claim about "emergence".

## Interactive visual

The RLHF data-flow figure includes verifiable rewards; the comparison table contrasts PPO (value network, reward model) with GRPO (group baseline, verifier).

## Engineering application

Verifiable rewards work when the domain has cheap, reliable checkers: math (sympy), code (unit tests), formal proofs, structured outputs. They fail for open-ended writing, where a judge is unavoidable. Curate problems with unambiguous answers and deduplicate against evaluation sets.

## Code

```python
advantages = (rewards - rewards.mean()) / (rewards.std() + 1e-8)
```

## Experiment

Full GRPO training is **planned** (needs GPU workers). The executable lab today is the DPO toy and reward-hacking simulation; use the benchmark runner to evaluate candidate reasoning outputs with exact match.

## Failure modes

- Verifier bugs that accept wrong answers — the policy will exploit them.
- Groups with zero variance (all rewards equal) give zero advantage.
- Reward sparsity: pass/fail on hard problems yields little gradient signal.
- Contamination between training problems and math benchmarks.

## References

- Shao et al., *DeepSeekMath: Pushing the Limits of Mathematical Reasoning in Open Language Models*, arXiv:2402.03300.
- DeepSeek-AI, *DeepSeek-R1*, arXiv:2501.12948.
- Cobbe et al., *Training Verifiers to Solve Math Word Problems*, arXiv:2110.14168.
