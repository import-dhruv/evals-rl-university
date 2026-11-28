# 5. Choosing when you are not sure: bandits and exploration

## A story to start

Imagine five slot machines in a arcade. Each has a hidden probability of paying out. You have 100 coins. Every coin you spend is a coin you cannot get back.

What do you do?

If you always pull the first machine, you never learn about the others — maybe one pays twice as often. If you try every machine equally, you waste coins on bad ones. The best strategy balances **trying new things** (exploration) with **using what you already know** (exploitation).

This tiny problem is the **multi-armed bandit**, and it contains the central dilemma of all reinforcement learning.

## Step 1: write down what you know and what you do not

For each machine $a$, define its true mean reward $\mu_a$ — the average payout if you pulled it forever. You do not know $\mu_a$. You do know:

- how many times you pulled machine $a$: $n_a$
- the average reward you observed from it: $\hat\mu_a$

Your estimate $\hat\mu_a$ is a guess of $\mu_a$. Early on, $n_a$ is small so the guess is shaky. Later it steadies.

A good strategy must keep two kinds of knowledge separate:

1. **Which machine looks best so far** — from $\hat\mu_a$.
2. **How unsure we are about each machine** — from $n_a$.

## Step 2: epsilon-greedy — the simplest sensible rule

Let $\varepsilon$ (epsilon) be a small number like 0.1. The rule is:

- With probability $1-\varepsilon$: pull the machine with the biggest $\hat\mu$ (exploit).
- With probability $\varepsilon$: pick a random machine (explore).

Think of it as "mostly go with your favourite, but every tenth time, look around".

This is easy to implement and surprisingly strong. Its weakness is that it explores *uniformly*: it is just as likely to try a machine you already know is terrible as one you are unsure about.

## Step 3: a better idea — explore what you are unsure about

Suppose machine A has been tried 90 times and averages 5 coins. Machine B has been tried twice and averages 4 coins. Which should you try next?

A greedy rule says A (5 > 4). But B is barely sampled — its true value could be 8. We should be **optimistic** about poorly measured machines.

The **UCB** rule adds a bonus to each estimate:

$$
\text{score}_a = \hat\mu_a + c\sqrt{\frac{\log t}{n_a}},
$$

where $t$ is the total number of pulls so far. Look at the behaviour:

- If $n_a$ is large, the bonus shrinks — we are confident, so we trust $\hat\mu_a$.
- If $n_a$ is small, the bonus grows — we are unsure, so we give the machine the benefit of the doubt.
- The $\log t$ term slowly raises everyone's bonus so we never stop exploring entirely.

This is the idea of **optimism in the face of uncertainty**. It is one of the most useful ideas in all of RL.

## Step 4: Thompson sampling — act on a plausible world

Another approach is even more natural. Instead of computing a single estimate and a bonus, keep a *belief* about each machine's true value. For machine A, your belief might be "probably around 5, but could be 4 or 6".

Now, each turn:

1. Draw one possible value from each machine's belief.
2. Pull the machine with the largest drawn value.
3. Update the belief for the machine you pulled.

This is **Thompson sampling**. It explores automatically because an uncertain machine sometimes produces a high draw, and exploits automatically because a confidently bad machine rarely does.

Think of it as asking: "If I had to bet on one possible world right now, which machine would be best in that world?" Then acting on the answer.

## Step 5: regret — how do we measure success?

The best possible strategy, if you knew all the $\mu_a$, would always pull the best machine with mean $\mu^*$. **Regret** after $t$ steps is the reward you missed compared with that perfect strategy:

$$
R_t = t\mu^* - \mathbb{E}\left[\sum_{i=1}^{t} r_i\right].
$$

Regret grows when you explore bad machines — but exploration is an *investment* that reduces future regret. Good algorithms have regret that grows roughly like $\log t$, meaning the extra cost of not knowing eventually becomes tiny compared with the total reward.

A fixed $\varepsilon$-greedy strategy has regret growing linearly in $t$ because it keeps making random mistakes forever. Decaying epsilon over time fixes this.

## Step 6: a worked example

Three machines with true means: A = 1, B = 2, C = 10. You do not know them.

With $\varepsilon=0.1$, about 10% of 1000 pulls are random: roughly 333 random pulls, about 111 on each machine, plus 667 greedy pulls almost all on C once C looks best. Total reward ≈ $111(1+2+10) + 667\times10 \approx 1443 + 6670 = 8113$.

Perfect knowledge would give $1000\times10 = 10000$. Regret ≈ 1887. With decaying epsilon, most of those early exploratory pulls still happen, but the later waste vanishes, and regret grows much more slowly.

The point is not the exact arithmetic. It is that exploration has a measurable price and a measurable payoff.

## Step 7: non-stationary worlds

So far we assumed the machines never change. In real life they do: a user's tastes shift, a website changes, a reward model is updated.

Then old data becomes misleading. We need to **forget** gradually, using a running average that weights recent rewards more heavily:

$$
\hat\mu_a \leftarrow \hat\mu_a + \alpha(r - \hat\mu_a).
$$

The parameter $\alpha$ controls how fast we adapt. Large $\alpha$ reacts quickly but is noisy; small $\alpha$ is steady but slow. This is the same update rule we will meet in TD learning.

## Step 8: logging propensities

If you deploy a bandit on real users, record the probability with which each action was chosen (its **propensity**). Without it you cannot later estimate what would have happened under a different policy — you cannot do off-policy evaluation. This is a small engineering detail with enormous scientific consequences.

## A tiny experiment you can do

Put three coins in cups with different hidden payout probabilities known only to a friend. Run 100 trials with epsilon-greedy, then with UCB. Count total reward. You will usually find that UCB wastes fewer trials on bad cups.

## Common misunderstandings

- "Explore more to always be safer." Excessive exploration is wasteful and can harm users.
- "The best-looking arm is the best arm." Early estimates are noisy.
- "Regret should be zero." You cannot know without trying; the best you can do is grow regret slowly.
- "Bandits are only about slot machines." Recommendation, A/B testing and prompt selection are all bandits.

## Glossary

- **Bandit**: a decision problem with one-step rewards and no state transitions.
- **Exploration**: trying uncertain actions to learn.
- **Exploitation**: choosing the best-known action to earn reward.
- **Regret**: reward lost compared with a perfect strategy.
- **UCB**: choosing by estimate plus uncertainty bonus.
- **Propensity**: probability an action was chosen, needed for offline evaluation.

## References

- Sutton & Barto, Chapter 2.
- The bandit experiments (`epsilon_greedy`, `ucb`, `thompson`) in this platform.
