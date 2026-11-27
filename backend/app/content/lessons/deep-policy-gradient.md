# Deep dive: the policy gradient theorem

## Setup

Let $\pi_\theta(a|s)$ be a differentiable policy and $J(\theta)=\mathbb{E}_{\tau\sim\pi_\theta}[G_t]$ the expected return. The difficulty is that the distribution over trajectories depends on $\theta$, and states may be continuous. The policy gradient theorem removes the derivative of the state distribution:

$$
\nabla_\theta J(\theta)=\mathbb{E}_{s\sim d^\pi, a\sim\pi}\big[\nabla_\theta\log\pi_\theta(a|s)\,Q^\pi(s,a)\big].
$$

The key cancellation comes from the log-derivative trick and the fact that the state-visitation distribution satisfies a stationary recursion. Without this result, policy gradients would require differentiating through the environment.

## Derivation sketch

Write $J(\theta)=\sum_s d^\pi(s)\sum_a Q^\pi(s,a)\pi_\theta(a|s)$. Differentiating yields terms from both $d^\pi$ and $\pi$. The derivative of $d^\pi$ can be expressed recursively in terms of itself and $\nabla\pi$; solving the recursion and substituting back causes all but the direct $\nabla\pi$ term to cancel. The result above follows. This is why REINFORCE is valid even when we never differentiate the environment.

## The log-derivative trick

$$
\nabla_\theta \pi_\theta(a|s)=\pi_\theta(a|s)\nabla_\theta\log\pi_\theta(a|s),
$$

so expectations over sampled actions give unbiased gradient estimates. For a Gaussian policy with mean $\mu_\theta$ and fixed variance $\sigma^2$,

$$
\nabla\log\pi(a|s)=\frac{(a-\mu_\theta)\nabla\mu_\theta}{\sigma^2}.
$$

For a softmax policy over logits $z$, $\nabla\log\pi(a|s)=(\nabla z_a)-\sum_b\pi(b|s)\nabla z_b$ — the feature of the chosen action minus the expected feature.

## Baselines

For any $b(s)$ independent of $a$,

$$
\mathbb{E}[\nabla\log\pi(a|s)b(s)] = \sum_a \pi(a|s)\nabla\log\pi(a|s)b(s) = b(s)\nabla\sum_a\pi(a|s)=0.
$$

Subtracting $b(s)$ from $Q$ therefore leaves the gradient unbiased while reducing variance. The optimal baseline for a scalar advantage is approximately $b^*=\mathbb{E}[Q^2]/\mathbb{E}[Q]$; the state value $V^\pi(s)$ is the standard practical choice.

## REINFORCE with baseline

```python
for episode in episodes:
    states, actions, rewards = rollout(policy)
    G = discounted_returns(rewards, gamma)
    for t, (s, a, G_t) in enumerate(zip(states, actions, G)):
        advantage = G_t - value_net(s)
        loss = -log_prob(policy(s), a) * advantage
        loss += c_v * (value_net(s) - G_t)**2
        optimise(loss)
```

Note the sign: gradient *ascent* on return is implemented as gradient *descent* on the negative surrogate.

## Variance and sample efficiency

Monte Carlo returns have variance growing with horizon; the baseline reduces but does not remove it. Actor-critic methods replace the full return with a bootstrapped advantage, trading bias for much lower variance. This is the central reason policy-gradient methods work in practice.

## Worked example

Softmax policy with two actions, logits $z_1,z_2$, $\pi(1)=0.7$. Feature of action 1 is $x_1=(1,0)$, action 2 is $x_2=(0,1)$. Then $\nabla\log\pi(1)=\nabla z_1 - (0.7\nabla z_1+0.3\nabla z_2)$. If $z$ is linear in a state feature $f$, this becomes $f - \mathbb{E}_\pi[f]$, the chosen feature minus the average. Multiplying by $A=2$ pushes logits toward the good action; multiplying by $A=-2$ pushes away.

## Failure modes

Forgetting to use old log-probabilities in off-policy corrections. Applying a baseline that depends on the action. Using returns normalised per episode when episode lengths vary wildly. Treating the gradient estimate as low-variance because the loss curve looks smooth.

## Experiment in this platform

Implement the numerical gradient check in the gradient-descent lesson, then verify your analytic policy gradient against finite differences on a two-action softmax. Run PPO's clipping visualisation to see how the surrogate modifies the ratio before the update.

## References

- Williams, R. J., *Simple statistical gradient-following algorithms for connectionist reinforcement learning* (1992).
- Sutton et al., *Policy Gradient Methods for RL with Function Approximation* (2000).
