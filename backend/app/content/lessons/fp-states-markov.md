# 6. States and memory: the Markov idea

## A story to start

Imagine a board game. You are on a square. You roll a die and move. Where you can go next depends on where you are now and the die — not on the long story of how you got here.

The game master does not need your diary. The current square contains everything relevant. That is the **Markov property**, and it is the trick that makes reinforcement learning mathematically tractable.

## Step 1: state versus history

Your **history** is everything that happened: every square you visited, every roll, every snack you ate. Your **state** is the current situation: "I am on square 17".

A state is a *summary* of history. A good state keeps everything that matters and throws away everything that does not.

If you are playing chess, the board position is a state. You do not need to know the sequence of moves that produced it — with one exception: whose turn it is, and castling rights, must be included. A state that forgets something important is a **bad state representation**, and learning will fail in confusing ways.

## Step 2: the Markov property in plain words

A process is Markov if:

> given the present, the future does not depend on the past.

In symbols:

$$
P(s_{t+1}\mid s_t, s_{t-1}, \dots, s_0) = P(s_{t+1}\mid s_t).
$$

The left side says "the chance of the next state given the whole history". The right side says "the chance of the next state given only the current state". The equality says history buys you nothing extra.

Why is this useful? Because without it, predicting the future would require remembering arbitrarily long histories, and we could never build a compact model.

## Step 3: a Markov chain you can draw

Three rooms: Kitchen, Hall, Garden. Suppose:

- From Kitchen: 80% stay in Kitchen, 20% go to Hall.
- From Hall: 50% go to Kitchen, 50% go to Garden.
- From Garden: 100% stay in Garden.

We can write this as a table where rows are "from" and columns are "to":

$$
P=\begin{pmatrix}
0.8 & 0.2 & 0\\
0.5 & 0 & 0.5\\
0 & 0 & 1
\end{pmatrix}
$$

Every row adds to 1, because from any room you must go *somewhere*. If a row does not add to 1, you have an error.

Now ask: if you start in the Kitchen, where are you likely to be after many steps? Since Garden is a trap you can never leave, eventually you end up there with probability 1. This long-run distribution is called the **stationary distribution**.

A stationary distribution $\pi$ satisfies

$$
\pi P = \pi.
$$

In words: if you weight the rooms by $\pi$ and take one step, you get back the same weights. Nothing changes any more.

## Step 4: states versus observations

Sometimes you cannot see the true state. In a card game you may not know your opponent's hidden cards. The true state includes all cards; your **observation** is only what you can see.

This is a **partially observable** problem. The Markov property may hold for the true state but not for your observation. Two different hidden situations can look identical to you but demand different actions.

Practical fix: give the agent **memory**. Feed it the last few observations, or a learned summary of history. A good memory restores the Markov property approximately.

This matters in language models too. The "state" of a conversation is not just the latest message; it includes the whole context window. If you truncate the history, you remove information the model needs.

## Step 5: adding actions — the MDP

A **Markov Decision Process** adds two things to a Markov chain:

1. **Actions** the agent can choose.
2. **Rewards** the agent receives.

Now the transition depends on both state and action:

$$
P(s'\mid s,a) = \text{chance of next state } s' \text{ after doing } a \text{ in } s.
$$

The word "decision" reminds us that the agent chooses $a$; the word "process" reminds us that the world decides $s'$ and the reward.

A **policy** is the agent's rule: given a state, which action? It can be deterministic ("always go right") or probabilistic ("70% right, 30% left").

## Step 6: trajectories

If we run a policy, we get a **trajectory**:

$$
s_0,\ a_0,\ r_1,\ s_1,\ a_1,\ r_2,\ s_2,\ \dots
$$

This is the diary of an episode. Even though the *state* is Markov, the trajectory is a sequence, and learning algorithms work by analysing many such sequences.

Saving full trajectories is essential. Aggregate scores cannot tell you *where* an agent went wrong; trajectories can.

## Step 7: terminal states

Some states end the episode, like reaching the goal or falling into a pit. These are **terminal** states. After a terminal state there are no more rewards.

A common bug is to treat a terminal state as if the agent could keep moving and collecting reward. Imagine a robot reaching the finish line and then repeatedly "reaching" it while standing still. Its estimated value becomes enormous and learning breaks.

In code, terminal states are handled with a `done` flag that stops bootstrapping. Always check that your environment marks them correctly.

## Step 8: why this chapter matters later

- **Bellman equations** are just a clever way of writing "value now equals reward now plus discounted value of the next state".
- **Q-learning** learns a number for each state–action pair; it assumes the state summarizes what matters.
- **Agents with memory** need careful state design; a missing fact in the state is a missing capability.
- **Evaluation** of trajectories depends on reproducibility: same initial state and same seed should give the same path.

## A tiny experiment you can do

Write three cards: K, H, G. Make the transitions above. Start at K and simulate 20 steps with a die or random numbers. Count how often you visit each room. Repeat from H. In both cases you should drift toward G. That drift is convergence to a stationary distribution.

## Common misunderstandings

- "Markov means nothing has memory." It means the *state* contains what matters; the state itself can encode memory.
- "The observation is the state." Only when everything relevant is visible.
- "Rows of a transition matrix can sum to anything." They must sum to 1.
- "A terminal state still earns future reward." No; the episode ends.

## Glossary

- **State**: a summary of the current situation.
- **History**: everything that happened before.
- **Markov property**: the future depends only on the present state.
- **Transition probability**: chance of the next state given current state and action.
- **Policy**: rule from states to actions.
- **Trajectory**: sequence of states, actions and rewards.
- **Terminal state**: state where the episode ends.

## References

- Sutton & Barto, Chapter 3.
- The Gridworld and Markov-chain labs in this platform.
