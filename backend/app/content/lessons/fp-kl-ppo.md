# 13. Staying close to a good teacher: KL and PPO

## A story to start

A student has a good teacher. Each day the teacher suggests a small improvement. If the student ignores the teacher and reinvents everything overnight, things usually get worse.

So we want two rules: make progress, but do not change too much at once. This is the idea behind **KL divergence** and **PPO**.

## Step 1: measuring how different two policies are

A policy is a probability distribution over actions. To compare two policies, compare their probabilities on the same states.

If the teacher says "left 90%, right 10%" and the student says "left 10%, right 90%", they are very different. If both say "left 89%, right 11%", they are close.

**KL divergence** measures this difference:

$$
\mathrm{KL}(\pi_{\text{new}}\|\pi_{\text{old}}) = \sum_a \pi_{\text{new}}(a)\log\frac{\pi_{\text{new}}(a)}{\pi_{\text{old}}(a)}.
$$

The formula looks fearsome but the idea is an average surprise: "on actions the new policy chooses, how surprised would the old policy be?" If the old policy gave a tiny probability to those actions, surprise is large and KL is large.

KL is never negative, and is zero only when the policies are identical. It is not symmetric — swapping the order gives a different number — but that detail rarely matters for a first understanding.

## Step 2: the trust region idea

Suppose an update improves the policy on the batch of data you just collected. If you change the policy hugely, that batch may no longer represent what the new policy will do. The improvement estimate becomes invalid.

So we keep the new policy within a **trust region** around the old one: KL ≤ some small limit. TRPO enforces this with a complicated second-order optimisation. PPO approximates it with a much simpler trick.

## Step 3: the probability ratio

For an action $a$ in state $s$, define

$$
r(\theta) = \frac{\pi_\theta(a|s)}{\pi_{\theta_{\text{old}}}(a|s)}.
$$

If $r=1$, nothing changed. If $r=1.5$, the new policy likes this action 50% more. If $r=0.7$, it likes it 30% less.

We compute this from log-probabilities: $\exp(\log\pi_\theta - \log\pi_{\text{old}})$. It is vital that the old log-probabilities were saved before any update. Recomputing them after step one quietly destroys the trust region.

## Step 4: the clipped objective

The unclipped policy-gradient objective is $r A$, where $A$ is the advantage. PPO instead uses

$$
L = \mathbb{E}\big[\min(rA,\ \mathrm{clip}(r,1-\epsilon,1+\epsilon)A)\big].
$$

The `clip` command says: if $r$ goes outside the range $[1-\epsilon, 1+\epsilon]$, pretend it stopped at the boundary. Usually $\epsilon=0.2$.

Take $A>0$ (a good action):

- $r=1.1$: objective 1.1 (normal improvement).
- $r=1.5$: unclipped would be 1.5, clipped is 1.2, min is 1.2 — no extra credit for pushing further.

Take $A<0$ (a bad action):

- $r=0.8$: objective -0.8.
- $r=0.5$: unclipped -0.5, clipped -0.8, min -0.8 — no extra credit for pushing the probability lower.

The flat parts are the guardrail. Once the ratio has moved 20%, the gradient from that token becomes zero. The policy cannot be yanked by one batch.

## Step 5: why the min matters

If we used only the clipped term, the objective would be flat everywhere outside the range and also flat deep inside it — no gradient at all in the safe region. If we used only the unclipped term, no protection. Taking the smaller of the two gives normal gradients inside the range and a plateau outside.

This is a neat piece of engineering: a simple `min` achieves something close to a constrained optimisation.

## Step 6: the full PPO loss

In practice we add two more terms:

$$
L_{\text{total}} = L_{\text{clip}} - c_v L_{\text{value}} + c_e H(\pi).
$$

- The value loss teaches the critic.
- The entropy term rewards staying uncertain, delaying collapse.

Signs: we maximise this objective (or minimise its negative). Different libraries use different conventions, so check before comparing logs.

## Step 7: in language models

For RLHF, PPO operates on tokens. The ratio is per token:

$$
r_t = \frac{\pi_\theta(y_t|s_t)}{\pi_{\text{old}}(y_t|s_t)}.
$$

Advantages come from a reward model at the end of the response, distributed backwards by GAE. A KL penalty to the *reference* SFT model keeps the assistant from drifting into strange text. Monitor two different KLo: to the old policy (trust region) and to the reference (alignment guardrail).

## Step 8: diagnostics that matter

- **KL to old**: should stay small.
- **KL to reference**: should grow slowly, not explode.
- **Clip fraction**: above roughly 20% suggests too-large updates.
- **Entropy**: falling to zero means lost exploration.
- **Reward versus gold score**: they can diverge; that is reward hacking.

## A tiny experiment you can do

Open the PPO clipping visual and set epsilon to 0.05, then 0.4. Watch the flat region shrink and grow. Ask: with a very large epsilon, what protection remains? Answer: very little.

## Common misunderstandings

- "Clipping enforces an exact KL limit." It approximates one; always measure actual KL.
- "More epochs on the same batch is free." It is exactly what clipping is trying to guard against.
- "PPO is a different algorithm from policy gradients." It is a stabilised policy-gradient method.

## Glossary

- **KL divergence**: a measure of how different two probability distributions are.
- **Trust region**: a limit on how far an update may move the policy.
- **Ratio**: new probability divided by old probability.
- **Clipping**: capping the ratio to limit update size.

## References

- Schulman et al., arXiv:1707.06347 (PPO) and arXiv:1502.05477 (TRPO).
