## Concept

Tabular temporal-difference (TD) learning combines Monte Carlo sampling with Bellman bootstrapping: update estimates from sampled transitions using other estimates as targets.

- **Q-learning** is off-policy: the target uses $\max_{a'}Q(s',a')$, regardless of the action actually taken. It learns the optimal policy while following an exploratory one.
- **SARSA** is on-policy: the target uses $Q(s',a')$ for the action the policy will actually take. It learns the value of the exploratory policy.
- **Expected SARSA** averages over the policy's action distribution, reducing variance.

## Mathematics

Q-learning update:

$$
Q(s,a) \leftarrow Q(s,a) + \alpha\left[r + \gamma \max_{a'} Q(s',a') - Q(s,a)\right].
$$

SARSA update:

$$
Q(s,a) \leftarrow Q(s,a) + \alpha\left[r + \gamma Q(s',a') - Q(s,a)\right].
$$

Expected SARSA:

$$
Q(s,a) \leftarrow Q(s,a) + \alpha\left[r + \gamma \sum_{a'}\pi(a'|s')Q(s',a') - Q(s,a)\right].
$$

The bracketed term is the TD error $\delta$. With $\epsilon$-greedy exploration, Q-learning can learn a greedy policy that avoids a trap, while SARSA learns to avoid it *while exploring* — a real behavioural difference in stochastic environments.

## Interactive visual

The trajectory view animates an episode after training; the Q heatmap shows state values. Policy snapshots at several training stages show how greedy behaviour emerges.

## Engineering application

Tabular algorithms are the testing ground for RL engineering: if your replay buffer, target network, or advantage estimator is wrong, it will show up here in a simplified form. Always compare against value iteration as an upper bound on the same MDP.

## Code

```python
delta = reward + gamma * max(Q[next_state]) - Q[state, action]
Q[state, action] += alpha * delta
```

## Experiment

Implement the Q-learning update in the exercise. Then run `q_learning`, `sarsa`, and `expected_sarsa` with identical seeds and 300 episodes. Compare final-window reward and success rate; explain differences using the on-policy/off-policy distinction.

## Failure modes

- Updating with the reward from the wrong transition (off-by-one in the tuple).
- Using `max` over Q values before any learning has happened (initial tie-breaking bias).
- Alpha decay too fast → policy freezes early; too slow → never converges.
- No episode cap → an agent trapped in a loop never terminates.

## References

- Sutton & Barto, Chapters 5–6.
- Watkins & Dayan, *Q-learning* (1992).
