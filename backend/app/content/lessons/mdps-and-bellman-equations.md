## Concept

A Markov Decision Process (MDP) formalises an agent interacting with an environment: at each step the agent observes state $s$, chooses action $a$, receives reward $r$, and transitions to $s'$. The Markov assumption says the future depends only on the current state and action, not on history.

An MDP is a tuple $(\mathcal{S}, \mathcal{A}, P, R, \gamma)$ with transition probability $P(s'|s,a)$, reward $R(s,a,s')$, and discount factor $\gamma \in [0,1)$.

## Mathematics

The return is the discounted sum $G_t = \sum_{k=0}^{\infty} \gamma^k R_{t+k+1}$.

The **Bellman expectation equation** decomposes a value into immediate reward plus discounted expected future value:

$$
V^\pi(s) = \sum_a \pi(a|s)\sum_{s'} P(s'|s,a)\big[R(s,a,s') + \gamma V^\pi(s')\big].
$$

The **Bellman optimality equation** for state values:

$$
V^*(s) = \max_a \sum_{s'} P(s'|s,a)\big[R(s,a,s') + \gamma V^*(s')\big].
$$

For action values: $Q^*(s,a) = \sum_{s'}P(s'|s,a)[R(s,a,s') + \gamma \max_{a'} Q^*(s',a')]$.

The discount factor $\gamma$ trades off immediate versus future reward and guarantees convergence of the sum when $\gamma < 1$.

## Interactive visual

The Q-value heatmap shows learned state values across a gridworld; the policy arrows show the greedy action in each cell. Run value iteration and watch the values propagate outward from the goal.

## Engineering application

Every RL algorithm estimates one of these equations. Dynamic programming assumes you know $P$ and $R$; Monte Carlo and TD methods estimate them from data. Recognising which equation an algorithm is approximating is the fastest way to debug it.

## Code

```python
def bellman_update(V, s, P, R, gamma, policy):
    return sum(
        policy(a | s) * sum(P(s2 | s, a) * (R(s, a, s2) + gamma * V[s2]) for s2 in states)
        for a in actions
    )
```

## Experiment

Run `value_iteration` and `policy_iteration` on the 4x4 gridworld. Compare iteration counts and verify that both produce the same greedy policy. Then increase `gamma` to 0.99 and observe how the value landscape changes.

## Failure modes

- Zero rewards everywhere → no learning signal; use a small step cost.
- $\gamma$ too small → myopic policy that ignores the goal.
- Treating a stochastic environment as deterministic → policy fails at execution time.

## References

- Sutton & Barto, *Reinforcement Learning: An Introduction*, Chapters 3–4.
- Bellman, R. E., *Dynamic Programming* (1957).
