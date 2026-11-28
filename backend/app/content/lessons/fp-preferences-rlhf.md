# 14. Learning from preferences: reward models, DPO and GRPO

## A story to start

Ask ten people to "score this answer from 1 to 10" and you will get ten different numbers. But show them two answers and ask "which is better?" and they usually agree.

Comparisons are easier than absolute scores. This simple observation underpins modern alignment: instead of asking humans to assign rewards, we ask them to choose. Then we build a machine that predicts those choices.

## Step 1: preference data

One example is a triple: prompt, chosen answer, rejected answer. We say the chosen answer is *preferred* to the rejected one for that prompt.

Good preference data covers the kinds of prompts users will actually send, includes hard cases where the better answer is only slightly better, and records who chose what so agreement can be measured.

## Step 2: the Bradley–Terry model

We want a score function $r(x,y)$ that gives higher numbers to preferred answers. The Bradley–Terry model says:

$$
P(y_w \succ y_l\mid x) = \sigma\big(r(x,y_w)-r(x,y_l)\big).
$$

The symbol $\sigma$ is the logistic function, which turns any number into a probability between 0 and 1. If the two scores are equal, probability is 0.5 — a coin flip. If the chosen score is much higher, probability approaches 1.

Note that only the *difference* matters. Adding 100 to both scores changes nothing. Reward values are meaningful only within a prompt.

## Step 3: training the reward model

Show the model a preference pair. It computes both scores and predicts the chance the chosen one wins. Compare with the human choice, measure how surprised the model was, and nudge its parameters. Repeat millions of times.

This is ordinary supervised learning with a pairwise loss. The reward model is just a classifier that outputs a scalar score.

## Step 4: RLHF — use the reward to train a policy

Now we have a score machine. The obvious next step: generate answers and train the language model to maximise the score.

But a learned score machine can be fooled. If we optimise too hard, the policy finds strange answers that score highly but humans dislike. So we add a leash: KL divergence from the original helpful assistant. The objective is

$$
\text{reward} - \beta\times\text{KL}(\pi\|\pi_{\text{ref}}).
$$

This is PPO from chapter 13, with the reward model supplying the score.

## Step 5: DPO — removing the middle machine

There is a surprising shortcut. The best possible policy under the KL-constrained objective has a known mathematical shape: it is the reference policy tilted by the reward.

When we solve that equation for the reward and plug it into the preference probability, the reward model cancels out. What remains is a loss that directly compares the policy to the reference on preference pairs:

$$
L_{\text{DPO}}=-\log\sigma\left(\beta\log\frac{\pi_\theta(y_w)}{\pi_{\text{ref}}(y_w)}-\beta\log\frac{\pi_\theta(y_l)}{\pi_{\text{ref}}(y_l)}\right).
$$

Read it slowly: for the chosen answer, how much did the policy move above the reference? For the rejected answer, how much did it move below? The gap should grow.

DPO is much simpler to run — no reward model, no rollouts. But it is **offline**: it can only learn from the fixed pairs it was given.

## Step 6: GRPO and verifiable rewards

For math and code, we do not need a human preference or a reward model. We can check the answer. GRPO takes a prompt, samples several answers, scores them with a verifier, and rewards answers better than the group average.

Advantages are computed as

$$
A_i=\frac{r_i-\text{mean}(r)}{\text{std}(r)}.
$$

This is like grading a class relative to its own average instead of against a fixed rubric. It removes the need for a value network and works well for long reasoning traces.

## Step 7: putting the family together

- **SFT** teaches the model to answer in the right style.
- **Preference data** says which style is better.
- **Reward models** turn comparisons into scores.
- **PPO** optimises the score with a leash.
- **DPO** skips the score machine using an algebraic trick.
- **GRPO** uses verifiable checks and group comparisons.
- **Verifiers** replace humans when correctness is objective.

Each solves a different engineering problem. None is magic.

## Step 8: failure modes

Preference data can be biased; a judge can prefer long answers; a reward model can be wrong on new styles; DPO can overfit its fixed pairs; verifiers can contain bugs. Always keep an evaluation that is independent of the training signal.

## A tiny experiment you can do

Run the DPO toy lab with beta 0.05 and 0.5. Watch how the margin grows differently. Then run the reward-hacking lab and connect the shape of the curve to the need for the KL leash.

## Glossary

- **Preference pair**: chosen and rejected answers for one prompt.
- **Reward model**: a learned scorer trained on comparisons.
- **DPO**: direct optimisation of preferences without a reward model.
- **GRPO**: group-relative policy optimisation using verifiable rewards.
- **Verifier**: a checker for objective correctness.

## References

- Ouyang et al., arXiv:2203.02155.
- Rafailov et al., arXiv:2305.18290.
- Shao et al., arXiv:2402.03300.
