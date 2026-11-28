# 12. Policy gradients: learning by praise and blame

## A story to start

A teacher watches a student answer questions. When the student gets a good grade, the teacher says "do more of what you just did". When the grade is bad, "do less of that".

That is a **policy gradient** method. Instead of learning a value for every state and then choosing the best action, it directly adjusts the policy: increase the probability of actions that led to good outcomes, decrease the probability of actions that led to bad ones.

## Step 1: a policy that can be nudged

A deterministic policy says "always go left". A probabilistic policy says "go left with 70% chance, right with 30%". The probabilities are controlled by parameters $\theta$.

Changing $\theta$ changes the probabilities, which changes which actions are sampled, which changes reward. We want to change $\theta$ in the direction that increases expected reward.

The difficulty: we cannot differentiate through the world. We do not have a formula for how the environment responds. The **policy gradient theorem** miraculously gives us a gradient without differentiating the environment.

## Step 2: the log trick

Suppose an action was chosen with probability $p$. If we increase the probability, actions we observed become more likely. The mathematical tool is

$$
\nabla p = p\,\nabla\log p.
$$

So the gradient of expected reward becomes an expectation of

$$
\nabla\log \pi(a\mid s)\times \text{score of that action},
$$

where the "score" is the return or advantage.

Read it as: "direction that makes this action more likely × how good the action turned out to be".

If the score is positive, push toward the action. If negative, push away. This is praise and blame.

## Step 3: why we use a baseline

Raw returns are noisy. In one episode a good action might be followed by bad luck and get a low return.

Subtracting a baseline $b(s)$ — usually the state value $V(s)$ — fixes this. The difference $A = G - b(s)$ is the **advantage**: how much better the outcome was than expected.

Crucially, subtracting a baseline that does not depend on the action does not change the expected gradient. It only reduces variance. It is like comparing a student to their own average instead of to an arbitrary number.

## Step 4: REINFORCE

The simplest algorithm:

1. Play a full episode.
2. Compute discounted returns for each step.
3. Subtract a baseline.
4. For each step, increase the log-probability of the action taken in proportion to the advantage.

It works, but it waits for whole episodes and has high variance. It is the "Monte Carlo" of policy gradients.

## Step 5: actor-critic

Add a critic that learns $V(s)$. The actor uses advantages from the critic rather than full returns. Now learning can happen after every step, with lower variance.

The critic is a moving target: as it changes, the advantages change. This coupling can make training unstable. Practical fixes include separate learning rates, target networks and advantage normalisation.

## Step 6: a worked softmax example

Two actions, logits $z_1=2, z_2=0$. Softmax probabilities about 0.88 and 0.12. Chosen action 1, advantage +3, learning rate 0.1.

The gradient of $\log\pi(1)$ with respect to $z_1$ is $1-\pi(1)=0.12$; with respect to $z_2$ it is $-\pi(1)=-0.88$.

Update: $z_1 += 0.1\times3\times0.12 = 0.036$; $z_2 += 0.1\times3\times(-0.88) = -0.264$.

The already-favoured action got a small push; the alternative got pushed down more. New probabilities roughly 0.92 and 0.08. The policy moved toward the praised action.

## Step 7: why probabilities, not certainties?

If the policy became 100% sure of one action, it would never try alternatives and could not discover that another action is better. Keeping probabilities soft preserves exploration. Entropy regularisation adds a reward for staying uncertain.

## Step 8: failure modes

- High variance: one lucky episode can push the policy hard in a bad direction.
- Collapse: entropy falls to zero and exploration stops.
- Stale advantages: critic not updated, so praise is based on old beliefs.
- Wrong baseline: subtracting something that depends on the action biases the gradient.

PPO, which we meet next, is largely a set of guardrails around this basic praise-and-blame idea.

## A tiny experiment you can do

Run the gradient-descent lab with `func=sine` and a learning rate sweep. Then inspect a PPO clipping chart: the flat region is the guardrail that stops praise from turning into a reckless jump.

## Glossary

- **Policy gradient**: gradient of expected reward with respect to policy parameters.
- **Advantage**: how much better an action was than expected.
- **Baseline**: action-independent reference subtracted to reduce variance.
- **Entropy**: measure of how spread out the action probabilities are.

## References

- Williams (1992), REINFORCE.
- Sutton et al. (2000), Policy Gradient Methods with Function Approximation.
