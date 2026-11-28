# 9. Learning from experience: Monte Carlo and TD

## A story to start

You are learning which route to work is fastest. One approach: drive the whole route every day, time it at the end, and remember the total. After many days you know which total is smallest. That is **Monte Carlo learning** — wait until the episode ends, then learn from the final outcome.

Another approach: after every minute, predict how long the rest of the trip will take based on where you are now. Compare your prediction with what actually happens a minute later, and adjust. You learn while you drive. That is **temporal-difference learning**.

Both work. They make different trade-offs.

## Step 1: Monte Carlo — learn from complete episodes

In a game, play until the end. Add up the discounted rewards to get the return $G$. For every state visited in that episode, nudge its estimated value toward $G$:

$$
V(s)\leftarrow V(s)+\alpha\big(G-V(s)\big).
$$

The bracket $G-V(s)$ is the **error**: how wrong our prediction was. $\alpha$ is how much we correct. If alpha is 0.1, we close 10% of the gap each time.

This is like adjusting a thermometer after reading the true temperature: move it a little toward the truth.

Monte Carlo is **unbiased**: the return it uses really is the expected future reward, on average. But it has high **variance**: one unlucky episode can give a very different return from another.

## Step 2: first visit versus every visit

If a state appears three times in one episode, do we update it three times?

- **First-visit MC**: use only the first appearance.
- **Every-visit MC**: use all three.

Both are reasonable. What is not reasonable is mixing them silently. Record which you used, because results can differ.

## Step 3: TD — learn after every step

Temporal difference does not wait for the episode to end. After one step we know the reward $r$ and the next state $s'$. We form a target:

$$
\text{target} = r + \gamma V(s').
$$

This target says: "I got this reward now, and I already have a guess about how good the next state is." Then we update:

$$
V(s)\leftarrow V(s)+\alpha\big(r+\gamma V(s')-V(s)\big).
$$

The bracket $r+\gamma V(s')-V(s)$ is the **TD error**.

Notice that the target contains an estimate $V(s')$ that may itself be wrong. That is called **bootstrapping**: learning from a guess. It introduces bias, but it dramatically reduces variance because we no longer wait for a long noisy return.

## Step 4: the bias–variance trade-off, in plain language

Monte Carlo says: "I will use the truth, even though it takes ages to arrive and wobbles a lot."

TD says: "I will use my current guess immediately, even though the guess might be wrong."

Early in learning, the guess is bad, so TD can be quite biased. Later, as values improve, TD becomes accurate and learns much faster. This is why TD methods dominate practical RL.

## Step 5: a worked example

Two states: A then B then goal. Reward on reaching goal +1, other steps 0, gamma 1 for simplicity.

Initial values: $V(A)=0, V(B)=0$. Alpha 0.5.

Episode: A → B → goal.

TD updates in reverse? No — TD updates as it goes:

- At A: target $0 + 1\times V(B)=0$, error 0, no change.
- At B: target $1 + 1\times V(\text{goal})=1$, error $1-0=1$, $V(B)\leftarrow0.5$.

Next episode:

- At A: target $0+V(B)=0.5$, error 0.5, $V(A)\leftarrow0.25$.
- At B: target 1, error 0.5, $V(B)\leftarrow0.75$.

Slowly the knowledge of the goal spreads backwards. With Monte Carlo, the first episode would set both $V(A)$ and $V(B)$ toward the full return 1 in one go — fast but based on a single sample.

## Step 6: eligibility traces — the middle ground

What if we want TD's speed and MC's long-range credit? **Eligibility traces** mark recently visited states as "responsible". When a reward arrives, every recently visited state gets a share, decaying with distance.

A trace for state $s$ is updated by

$$
e(s)=\gamma\lambda e(s) + \mathbb{1}[s_t=s].
$$

Then all states update using the same TD error scaled by their trace. With $\lambda=0$ this is ordinary TD; with $\lambda=1$ it behaves like Monte Carlo. Lambda is a knob for how far credit reaches.

## Step 7: why returns must be discounted consistently

If you train with gamma 0.9 and evaluate with gamma 1, your values are solving different problems. Keep gamma in the config, store it in the manifest, and use the same value everywhere.

## Step 8: what this means for deep RL

When the state space is too large for a table, we replace $V(s)$ with a neural network. The same ideas survive: Monte Carlo fits the network to actual returns; TD fits it to one-step targets. Add a replay buffer and a target network and you have DQN. The equations have not changed — only the function approximator has.

## A tiny experiment you can do

Toss a coin 10 times, coding heads 1 and tails 0. Predict the average after each toss. Update your prediction by moving 10% toward the observed result (TD-style). Then compare with the final average (Monte Carlo). Your running prediction wobbles less than the final target.

## Common misunderstandings

- "TD is always better than MC." TD is usually faster but can be biased; MC is a useful baseline.
- "The TD target is the true return." It is a one-step bootstrap.
- "Alpha should be as large as possible." Large alpha makes estimates chase noise.
- "Discounting only matters at the end." It shapes the target at every step.

## Glossary

- **Return**: total discounted future reward.
- **TD error**: target minus current estimate.
- **Bootstrapping**: estimating from another estimate.
- **Eligibility trace**: a decaying record of recent visits used for credit assignment.

## References

- Sutton & Barto, Chapters 5–7.
