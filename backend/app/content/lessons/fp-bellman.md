# 8. The Bellman equation: today's choice and tomorrow's value

## A story to start

Imagine you are saving money to buy a bicycle costing £100. Each day you can either put £10 in a jar or spend it on sweets worth £10 of happiness today.

How do you decide? If you only think about today, sweets win every time. If you think about the bicycle, you need to know: "How much is the money in my jar worth *right now*, given what it will let me do later?"

That question is exactly what a **value function** answers, and the **Bellman equation** gives a simple way to compute it:

> The value of where I am now equals the reward I expect right away plus a discounted slice of the value of where I end up next.

That sentence is the whole equation. The symbols only make it shorter.

## Step 1: define value

Let $V(s)$ mean "the total discounted reward I expect from now on, starting in state $s$".

In the bicycle story:

- $V(\text{jar}=£90)$ is high, because one more day of saving buys the bicycle.
- $V(\text{jar}=£0)$ is lower, because many days of saving are needed.
- $V(\text{bicycle owned})$ is the happiness of riding, with no more saving needed.

Value is not a reward you receive now. It is a *prediction of the future*.

## Step 2: the one-step decomposition

Suppose from state $s$ you take action $a$. You get reward $r$ immediately and land in state $s'$. Then

$$
\text{value now} = \text{reward now} + \gamma \times \text{value of next state}.
$$

In symbols, for a particular action:

$$
Q(s,a) = r(s,a) + \gamma V(s').
$$

$Q(s,a)$ is the **action value**: the expected future reward if you take action $a$ in state $s$ and then behave well afterwards.

If the next state is uncertain, we average over all possible next states, weighting each by its chance:

$$
Q(s,a)=\sum_{s'}P(s'\mid s,a)\big[r(s,a,s')+\gamma V(s')\big].
$$

The symbol $P(s'\mid s,a)$ is just "the chance of landing in $s'$".

## Step 3: policy value versus optimal value

If you follow a particular policy $\pi$, the value of a state is the average over the actions that policy chooses:

$$
V^\pi(s)=\sum_a \pi(a\mid s)\,Q^\pi(s,a).
$$

If instead you always choose the best action, you get the **optimal** value:

$$
V^*(s)=\max_a Q^*(s,a).
$$

The little star means "best possible". The word "max" means "pick the largest".

So there are two Bellman equations, one for a given policy and one for the best policy. They differ only by whether we average over the policy's actions or take the maximum.

## Step 4: why this is an equation and not just a description

Look at $V(s) = r + \gamma V(s')$. The unknown $V$ appears on both sides. That makes it a **fixed-point equation**: we are looking for values that make the statement true.

How do we find them? Start with all values set to zero, then repeatedly apply the equation:

1. Compute new values from the old ones.
2. Replace old with new.
3. Repeat until the numbers barely change.

This is **value iteration**. It is like gradually spreading knowledge backwards from the goal: first the states next to the goal learn they are good, then their neighbours, and so on.

## Step 5: a worked grid

A tiny grid: start at A, one step to the right reaches goal G with reward +1. Every other step costs -0.04. Gamma = 0.9. Terminal states have value 0 afterwards.

Start with $V(A)=0, V(G)=0$.

Iteration 1: from A, going right gives $1 + 0.9\times0 = 1$. So $V(A)=1$.

If we add a middle state M: A → M → G. Iteration 1:

- $V(G)=0$
- $V(M)=1 + 0.9\times0 = 1$ (M can reach G)
- $V(A)=-0.04 + 0.9\times V(M)=-0.04+0.9=0.86$

Iteration 2:

- $V(M)=1$ still
- $V(A)=-0.04+0.9\times1=0.86$ still

Converged. The value of A is slightly less than M because an extra step costs a little. Notice how the value propagated one step per iteration. That is why distant goals take many iterations.

## Step 6: why gamma makes this work

If $\gamma<1$, each step multiplies the influence of the future by another number less than 1. This makes the update a **contraction**: repeated application always settles down, no matter where you start.

If $\gamma=1$ in an endless task, values can grow forever and the iteration may never settle. This is why continuing tasks almost always use discounting.

A larger gamma means values travel further and the agent is more patient, but learning becomes slower and noisier. Gamma is a real design choice.

## Step 7: from equation to algorithm

Dynamic programming uses a known model of the world (you know $P$ and $r$). It can compute values exactly by sweeping all states.

When you do *not* know the model, you learn from experience:

- **Monte Carlo** waits for a whole episode and uses the actual return as the target.
- **TD learning** uses one observed reward plus the current estimate of the next state.

Q-learning and SARSA are TD control algorithms. They are approximations of the Bellman optimality and expectation equations using samples. When you understand the Bellman equation, every one of these algorithms becomes a variation on a theme.

## Step 8: common traps

- Forgetting that terminal states cannot collect more reward.
- Using a transition table whose rows do not sum to 1.
- Stopping iteration after a fixed count without checking whether values changed.
- Confusing $V(s)$ with $Q(s,a)$. One is "how good is this place", the other is "how good is this choice from here".

## A tiny experiment you can do

Draw four squares in a row. The last gives +1, every step costs -0.01, gamma 0.9. Start all values at 0 and update them by hand for five rounds. Watch the goodness spread backwards like ink in water.

## Glossary

- **Value function**: expected future discounted reward from a state.
- **Action value**: expected future reward from a state–action pair.
- **Bellman equation**: value equals immediate reward plus discounted next value.
- **Value iteration**: repeatedly applying the Bellman optimality equation.
- **Contraction**: a process that brings values closer together each round.

## References

- Sutton & Barto, Chapter 4.
- The value-iteration visualisation in this platform.
