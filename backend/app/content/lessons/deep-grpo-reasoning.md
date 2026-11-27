# Deep dive: GRPO and reasoning with verifiable rewards

## Why GRPO exists

PPO needs a value network of comparable size to the policy. For long reasoning traces this is expensive, and the value network must predict returns over thousands of tokens. GRPO replaces the learned value baseline with a *group baseline*: sample several completions for the same prompt and use their mean reward as the baseline. Memory drops because no critic is trained.

## Group-relative advantages

For prompt $x$, sample $G$ completions $y_1..y_G$ with rewards $r_1..r_G$. Define

$$
\hat A_i=\frac{r_i-\mathrm{mean}(\mathbf r)}{\mathrm{std}(\mathbf r)+\epsilon}.
$$

This is an unbiased estimate of the advantage under a baseline that does not depend on $y_i$. Standardisation puts rewards from different prompts on a common scale; without it, easy prompts with all rewards near 1 dominate the gradient.

## The objective

$$
J_{GRPO}=\mathbb{E}\left[\frac1G\sum_{i=1}^G\min\left(\frac{\pi_\theta(y_i|x)}{\pi_{old}(y_i|x)}\hat A_i,\ \mathrm{clip}(\cdot,1-\epsilon,1+\epsilon)\hat A_i\right)-\beta\,\mathrm{KL}(\pi_\theta\|\pi_{ref})\right].
$$

The clipping and KL terms are the same as PPO; only the advantage source changed. Compute ratios per token; GRPO is still a token-level policy-gradient method.

## Verifiable rewards

For math, code and formal tasks, rewards come from checkers:

- exact answer match after normalisation,
- symbolic equivalence (e.g. `sympy.simplify(a-b)==0`),
- unit tests (FAIL_TO_PASS and PASS_TO_PASS),
- format compliance and repetition penalties.

A verifiable reward is only as good as its checker. False accepts are catastrophic because the optimiser will find and exploit them. Unit-test the checker with known wrong answers before training.

## Zero-variance groups

If all $G$ completions receive the same reward, $\hat A_i=0$ and the group contributes no gradient. For easy prompts all completions are correct; for impossibly hard ones all fail. These groups waste compute. Practical mitigations: filter prompts by difficulty using a pilot pass, increase $G$ for hard prompts, or mix in a small process reward to break ties.

## Outcome vs process supervision

Outcome supervision gives one bit per trace. Process supervision rewards intermediate steps, giving denser credit but requiring step labels or a process reward model. Process rewards can be multiplied across steps, which makes long traces sensitive to one bad step; use a tempered product or a learned aggregator.

## Test-time compute

Sampling $k$ solutions and selecting by verifier gives pass@$k$

$$
\mathrm{pass@}k=1-\frac{\binom{N-k_c}{k}}{\binom{N}{k}},
$$

where $N$ is total samples and $k_c$ correct ones. Report accuracy versus tokens spent, not accuracy alone. A model with weaker pass@1 but better verifier alignment can win at a fixed inference budget.

## Worked example

$G=8$ completions, rewards $(1,0,1,0,0,1,0,0)$: mean 0.375, std about 0.48. Advantages: correct outputs get $(1-0.375)/0.48\approx1.30$, incorrect get $(0-0.375)/0.48\approx-0.78$. The gradient pushes correct traces up and incorrect down. If all 8 are correct, std is zero and we skip the group.

## Failure modes

Reward checker accepting wrong answers. Long traces causing memory spikes. KL rising unchecked. Using an LLM judge as the 'verifiable' reward defeats the purpose. Comparing pass@$k$ at different compute budgets.

## Experiment in this platform

Run the `reward_hacking` experiment and the GRPO visual. Inspect pass@$k$ curves in the best-of-N visual. Write an explanation of why group-relative advantages remove the value network and what risk they introduce.

## References

- Shao et al., *DeepSeekMath*, arXiv:2402.03300.
- DeepSeek-AI, *DeepSeek-R1*, arXiv:2501.12948.
- Cobbe et al., arXiv:2110.14168.
