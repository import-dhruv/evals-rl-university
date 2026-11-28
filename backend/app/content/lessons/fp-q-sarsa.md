# 10. Q-learning and SARSA: two ways to learn from mistakes

## A story to start

Two students are learning to navigate a maze.

Student A imagines the best possible route from every corner, even if they personally tend to wander. They learn an optimistic map of "what would be best".

Student B learns the routes they actually walk, including their own wandering. Their map is less optimistic but matches their behaviour.

Both are learning from experience. The difference is whether the target is the best action or the action they actually took. That single choice gives us **Q-learning** and **SARSA**.

## Step 1: action values

A state value $V(s)$ says how good a *place* is. An action value $Q(s,a)$ says how good a *choice* is from that place. For control — choosing actions — $Q$ is more direct.

When you know $Q$, choosing an action is easy: pick the largest $Q(s,a)$.

## Step 2: the Q-learning update

After taking action $a$ in state $s$, receiving reward $r$, and landing in $s'$:

$$
Q(s,a)\leftarrow Q(s,a)+\alpha\Big[r+\gamma\max_{a'}Q(s',a')-Q(s,a)\Big].
$$

The target uses $\max_{a'}$, the value of the *best* action in the next state, regardless of what the agent actually plans to do. This makes Q-learning **off-policy**: it learns the optimal policy while possibly behaving randomly to explore.

Think of it as "what is the best I could do from here?"

## Step 3: the SARSA update

SARSA is named after the sequence State–Action–Reward–State–Action:

$$
Q(s,a)\leftarrow Q(s,a)+\alpha\Big[r+\gamma Q(s',a')-Q(s,a)\Big].
$$

Here $a'$ is the action the policy will actually take next, including exploration. SARSA is **on-policy**: it learns the value of the policy being followed.

Think of it as "what will I probably do from here?"

## Step 4: why the difference matters

Imagine a patch of slippery ice next to the goal. The optimal route crosses it. An exploratory agent sometimes slips and falls off a cliff.

- Q-learning learns the value of the *optimal* route: cross the ice. It ignores the fact that exploration sometimes causes a fall, because its target uses max, not the exploratory action.
- SARSA learns the value of the *actual* behaviour: if the agent often slips while exploring, crossing the ice looks dangerous, and it learns to take a longer safe route.

Neither is universally better. Q-learning can learn a better final policy; SARSA behaves more cautiously while learning. In safety-sensitive settings, SARSA's caution is a feature.

## Step 5: exploration schedule

Both algorithms need exploration. With epsilon-greedy, the agent acts randomly with probability epsilon. Early epsilon should be high enough to discover good actions; later it should decay so the policy settles.

Decay too fast and the agent commits to a bad early guess. Decay too slowly and it never stops making random mistakes. Store the schedule with the experiment.

## Step 6: expected SARSA — averaging instead of sampling

Expected SARSA replaces the sampled next action with an average over all actions under the policy:

$$
Q(s,a)\leftarrow Q(s,a)+\alpha\Big[r+\gamma\sum_{a'}\pi(a'|s')Q(s',a')-Q(s,a)\Big].
$$

Averaging removes the random choice of $a'$, reducing variance. It is on-policy like SARSA but steadier.

## Step 7: a worked update

Gridworld, two actions. $Q(s,\text{right})=0$, $Q(s',\text{up})=2$, $Q(s',\text{down})=5$, reward 0, gamma 0.9, alpha 0.5.

Q-learning target: $0+0.9\times\max(2,5)=4.5$. New value: $0+0.5(4.5-0)=2.25$.

If the policy is 80% up / 20% down, expected SARSA target: $0+0.9(0.8\times2+0.2\times5)=0.9\times2.6=2.34$. New value $1.17$.

Same situation, different targets. The numbers encode different questions.

## Step 8: maximisation bias

The max operator in Q-learning has a subtle flaw. If action estimates are noisy, the largest one is usually the one that got lucky with positive noise. Repeated bootstrapping amplifies this **overestimation bias**.

Double Q-learning fixes it by using one network to choose the action and another to evaluate it. Double DQN does the same with online and target networks. When your agent's Q values look far larger than the rewards it actually earns, suspect this bias.

## Step 9: debugging checklist

- Check that terminal states stop bootstrapping.
- Verify the reward comes from the transition you just took.
- Compare against value iteration on the same small MDP.
- Watch the ratio of Q values to observed returns.
- Try several seeds; a single curve can mislead.

## A tiny experiment you can do

Run the Q-learning and SARSA experiments in the lab with the same seed and 300 episodes. Compare final reward and the learned policy maps. Write one paragraph explaining which algorithm is learning about the optimal path and which about its own behaviour.

## Glossary

- **Off-policy**: learning about a policy different from the behaviour policy.
- **On-policy**: learning about the policy being followed.
- **Maximisation bias**: overestimation caused by taking a max over noisy estimates.

## References

- Sutton & Barto, Chapter 6.
- Watkins & Dayan, *Q-learning* (1992).
