# Deep dive: Q-learning convergence and overestimation

## The update and its fixed point

Q-learning applies the sample update

$$
Q(s,a)\leftarrow Q(s,a)+\alpha\big[r+\gamma\max_{a'}Q(s',a')-Q(s,a)\big].
$$

With tabular representation, visiting every state-action pair infinitely often and $\alpha_t$ satisfying $\sum\alpha_t=\infty$, $\sum\alpha_t^2<\infty$, the iteration converges almost surely to $Q^*$. The conditions matter: a constant $\alpha$ converges only to a neighbourhood whose radius grows with $\alpha$.

## Why the max biases upward

Let the true action values at $s'$ be $q_a$ and let estimates be $Q_a=q_a+\epsilon_a$ with independent zero-mean noise of variance $\sigma^2$. Then

$$
\mathbb{E}[\max_a Q_a]\ge \max_a q_a,
$$

with a gap that grows with the number of actions and $\sigma$. The max operator selects the most positive noise realization. This is **maximisation bias**, and it is systematic: repeated bootstrapping propagates it through the value function.

## Double Q-learning

Maintain two estimates $Q^A,Q^B$. Update one using the other for action selection:

$$
Q^A(s,a)\leftarrow Q^A(s,a)+\alpha\big[r+\gamma Q^B(s',\arg\max_{a'}Q^A(s',a'))-Q^A(s,a)\big].
$$

The selected action's value under $Q^B$ is unbiased for the true value of that action (assuming independent noise), so the positive selection bias is removed. At training time use the average or alternate the roles; at evaluation time either network can be used.

## Double DQN

In deep RL the target network plays the role of the second estimator:

$$
Y=r+\gamma Q(s',\arg\max_a Q(s',a;\theta);\theta^-).
$$

Online weights select the action; target weights evaluate it. The two networks are correlated because the target is a delayed copy, so the bias is reduced but not eliminated.

## Convergence rate intuition

For a fixed policy, the expected TD error contracts at rate $\gamma$ in sup norm. For control, the max operator is non-expansive, so the optimality operator is still a $\gamma$-contraction. Sample noise adds a variance term proportional to $\alpha\sigma^2/(1-\gamma)$. This is why high $\gamma$ and high $\alpha$ together produce unstable Q values: the noise floor scales as $1/(1-\gamma)$.

## Worked example

Ten actions with true values $q=0$ and estimate noise $\sigma=0.5$. The expected maximum of 10 Gaussian variables with $\sigma=0.5$ is about $0.5\times1.54\approx0.77$. Even though the true best action has value 0, the Q-learning target systematically adds about 0.77 per step. With $\gamma=0.9$ this compounds to an asymptotic overestimate near $0.77/(1-0.9)=7.7$. Double Q-learning removes most of this gap.

## Engineering checklist

1. Compare average Q values at convergence against actual episode returns.
2. Run Q-learning and SARSA on the same seeds;analyse differences via on-policy vs off-policy targets.
3. Decay $\epsilon$ slowly enough to cover all actions, but stop before the policy freezes.
4. Cap episode length so a trapped agent terminates.
5. Validate against value iteration as an upper bound on the same MDP.

## Failure modes

Using `max` before any learning has happened creates an initial tie-breaking bias toward low-index actions. Updating with a reward from the wrong transition. Using a target network that updates every step (no decorrelation). Ignoring terminal handling so bootstrapping continues past the goal.

## Experiment in this platform

Run the Q-learning exercise and implement the update. Then run `q_learning`, `sarsa`, and `expected_sarsa` with identical seeds. Compare final-window reward and inspect the Q heatmap artifact. Explain which algorithm learns the value of the exploratory policy rather than the greedy policy.

## References

- Watkins & Dayan, *Q-learning* (1992).
- Van Hasselt, arXiv:1509.06461.
- Sutton & Barto, Ch.6.
