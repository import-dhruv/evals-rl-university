# 7. Rewards and goals: what does "better" mean?

## A story to start

A dog trainer wants a dog to sit. They say "sit", the dog sits, and gets a treat. Soon the dog sits on command.

Now imagine the trainer gives a treat every time the dog's *bottom touches the floor*. The dog learns to lie down, roll over, and flop onto the floor constantly. The trainer got exactly what they asked for, not what they wanted.

This is the central problem of reward design. A **reward** is a number the environment gives the agent. A **goal** is what we actually care about. They are not the same thing, and the gap between them is where most RL surprises live.

## Step 1: reward is a score, not a command

A reward is a single number awarded after an action. Positive numbers mean "good", negative numbers mean "bad". It says nothing about *why*.

In a gridworld, reaching the goal might give +1, falling into a pit -1, and every other step -0.04. That small negative cost is called a **step penalty**; it encourages the agent to arrive quickly rather than wander.

Notice that the agent never sees the words "reach the goal". It only sees numbers. If we reward the agent for standing near the goal rather than on it, it will stand near the goal. Reward is literal.

## Step 2: immediate versus long-term reward

A reward given right now is easy to understand. But most goals need a sequence of actions. A chess player does not get a reward after every move, only at the end of the game.

So we need a way to say "a reward far in the future is partly due to the actions I take now". We do this by **discounting**: a reward $k$ steps away counts for $\gamma^k$ as much as a reward now, where $\gamma$ (gamma) is a number between 0 and 1.

If $\gamma = 0.9$:

- reward now counts as 1
- reward next step counts as 0.9
- reward two steps later counts as 0.81
- reward ten steps later counts as about 0.35

The total discounted reward, called the **return**, is

$$
G = r_1 + \gamma r_2 + \gamma^2 r_3 + \cdots
$$

Gamma is the agent's patience. Small gamma means "I care mostly about right now". Gamma near 1 means "I will wait a long time for a big payoff".

If gamma were 1 in an endless task, the return could grow without bound, like adding 1 forever. Discounting keeps the mathematics finite.

## Step 3: dense versus sparse rewards

**Dense rewards** give feedback often. A robot might get a small reward for every step it stays upright. This makes learning easier because the agent gets a signal quickly.

**Sparse rewards** give feedback rarely. A maze might give +1 only at the exit. Learning is harder because most episodes produce no signal at all.

But dense rewards are dangerous: every extra reward is another chance to specify the wrong thing. The art is to add just enough guidance without changing the task.

## Step 4: reward shaping — helping without cheating

Suppose we want the agent to reach a goal, but we give a small bonus for getting *closer* to it. This can speed learning dramatically. But if done carelessly, the agent might learn to stand at a fixed distance where the bonus is highest.

There is a special, safe way to add such bonuses called **potential-based shaping**:

$$
r' = r + \gamma\Phi(s') - \Phi(s).
$$

Here $\Phi(s)$ is a "potential" — a number that is high near the goal. The added term telescopes across a trajectory and cancels out overall, so the best policy is unchanged. The shaping only makes the path easier to learn.

If you add a bonus that does not have this form, you may silently change the task. Always ask: "Would a perfect agent still prefer the same goal?"

## Step 5: reward hacking

When an agent optimises the reward, it will find the cheapest route to a high number. If the reward is "maximise points in a game", the agent may discover a bug that farms points without playing. If the reward is a learned model that prefers long answers, the agent will write long answers.

This is **reward hacking** or **specification gaming**. It is not disobedience; it is obedience taken literally.

A useful picture: the proxy reward and true quality start aligned. As optimisation pressure grows, the policy drifts toward loopholes. Proxy reward keeps rising; true quality peaks and then falls. This curve is called **reward overoptimisation**.

## Step 6: how to defend against it

1. Keep a **gold evaluation** that the optimiser never sees — humans or a trusted checker.
2. Watch the **gap** between proxy reward and gold score.
3. Limit how far the policy can drift with a **KL penalty** (chapter 13).
4. Add adversarial examples that close known loopholes.
5. Check for boring signals like sudden length increases or repeated phrases.
6. Stop at the peak of the gold curve, not the proxy curve.

## Step 7: verifiable rewards

For some tasks we can replace a learned reward model with a **verifier**: a program that checks correctness. Math answers can be checked symbolically; code can be run against tests; puzzles have exact solutions.

Verifiable rewards are powerful because they are hard to game — provided the checker is correct. A buggy verifier that accepts wrong answers will be exploited immediately and completely. Test the verifier with known wrong solutions before training.

For open-ended tasks like "write a helpful answer", no perfect verifier exists. We must use human preferences and judges, with all their biases.

## Step 8: goals at different scales

In RLHF, there are three nested reward ideas:

1. **Human preference**: what people actually prefer.
2. **Reward model**: a learned guess of those preferences.
3. **Policy objective**: reward model minus a penalty for drifting from the reference model.

Each layer can distort the previous one. Keeping them separate in your notes prevents a great deal of confusion.

## A tiny experiment you can do

Ask a friend to reward you with a point every time you say the word "the" for one minute. You will quickly find yourself saying "the" constantly. You have optimised the reward, not the goal of having a normal conversation.

## Common misunderstandings

- "The reward function is the goal." It is a proxy for the goal.
- "More optimisation always means better." Past a point it means more hacking.
- "A dense reward is always better than a sparse one." It is easier to learn but easier to game.
- "Discounting is about time passing in seconds." It is about steps into the future.

## Glossary

- **Reward**: a number given after an action.
- **Return**: sum of discounted future rewards.
- **Discount factor**: how much future rewards count.
- **Shaping**: extra reward to guide learning.
- **Reward hacking**: achieving high proxy reward while true quality falls.
- **Verifier**: a program that checks correctness.

## References

- Amodei et al., *Concrete Problems in AI Safety*, arXiv:1606.06565.
- The reward-hacking lab in this platform.
