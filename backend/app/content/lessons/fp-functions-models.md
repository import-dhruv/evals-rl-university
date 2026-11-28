# 3. Functions and models: machines that turn inputs into answers

## A story to start

Think of a vending machine. You press a button (the **input**) and it drops a snack (the **output**). Press the same button again and, if the machine behaves, you get the same snack. The machine is a reliable rule: button → snack.

A **function** is exactly this kind of reliable rule, but with numbers or objects instead of buttons. If you put in the number 3 and the rule is "multiply by 2", you get 6. Put in 4, get 8. Same input, same output, every time.

A **model** is a function we use to stand in for something real that we do not fully understand. A weather model takes today's temperature, pressure and wind and outputs tomorrow's temperature. It is not the weather; it is a simplified rule that we hope is useful.

Reinforcement learning is largely about learning two such functions: one that predicts value, and one that decides what to do.

## Step 1: inputs, outputs and rules

Let us write a function as

$$
y = f(x).
$$

Read it as "y equals the rule f applied to x". The letter $f$ is just a name for the rule, like naming a vending machine "Machine A".

Examples:

- $f(x) = x + 2$. Put in 5, get 7.
- $f(\text{word}) = \text{length of word}$. Put in "cat", get 3.
- $f(\text{photo}) = \text{"dog" or "cat"}$. Put in a photo, get a label.

A function does not have to be a formula. Any consistent mapping counts.

## Step 2: what makes a function useful

A good model is **simple enough to use** and **faithful enough to be right**. These pull against each other.

Imagine drawing a line through five dots on paper. A straight line might miss some dots but capture the trend. A wildly wiggly line can pass exactly through all five dots but will be nonsense anywhere else. The wiggly line has **overfitted** — it memorised the examples instead of learning the pattern.

This tension is everywhere:

- A robot controller with too few rules cannot balance.
- With too many rules tuned to one floor surface, it fails on carpet.
- A judge that memorises benchmark answers scores well but is useless on new questions.

We will return to this trade-off many times.

## Step 3: parameters — the knobs on the machine

Most useful models have adjustable knobs. For a straight line, the rule is

$$
y = w x + b.
$$

Here $x$ is the input, $y$ the output, and $w$ and $b$ are **parameters**:

- $b$ (the bias) says where the line crosses the vertical axis when $x=0$.
- $w$ (the weight) says how steep the line is — how much $y$ changes when $x$ increases by 1.

If $w=2$ and $b=1$, then $f(3)=7$. If we change $w$ to 3, the same input gives 10.

**Learning** means adjusting the knobs until the outputs match what we want. That single sentence is the heart of nearly all of machine learning.

## Step 4: a model of a tiny world

Suppose a robot is in one of three rooms: kitchen, hallway, garden. We want a model that predicts how warm it will be. We could write:

$$
\text{temperature} = w_1(\text{is kitchen}) + w_2(\text{is hallway}) + w_3(\text{is garden}) + b.
$$

The brackets are 1 if true and 0 otherwise (like little switches). If $w_1=24$, $w_2=20$, $w_3=17$, the model predicts 24°C in the kitchen and so on.

This is a **linear model**: a weighted sum of features plus a bias. It looks trivial, but it is the starting point for value functions in RL. When we write $V(s) = w^\top x(s)$, we are saying exactly the same thing: "the value of state s is a weighted sum of properties of s".

## Step 5: how do we know if the model is wrong?

We need a **loss** — a number that says how bad the model's answers are. The simplest is the squared difference:

$$
\text{loss} = (f(x) - y_{\text{true}})^2.
$$

If the model predicts 22°C and it is really 24°C, the loss is $(22-24)^2 = 4$. If it predicts 30°C, the loss is 36 — much worse. Squaring makes big mistakes hurt more.

For many examples we add up the losses and average them. Learning is then: change the knobs to make this average smaller.

Think of it like adjusting a shower. You feel the water (the loss), and you nudge the tap (the parameter) until it feels right. You do not need a formula for "perfect shower" — you need a signal that tells you which way to turn.

## Step 6: probabilities as model outputs

Sometimes we do not want a single number but a chance for each possibility. If a model decides between two actions, it might output:

- action left: 0.8
- action right: 0.2

These numbers must be **non-negative** and **add to 1**. We make that happen with a construction called **softmax**. Take raw scores (say 2 and 0), turn each into $e^{\text{score}}$, then divide by the total:

$$
P(\text{left}) = \frac{e^2}{e^2+e^0} \approx \frac{7.39}{8.39} \approx 0.88.
$$

The exponential makes positive scores big and negative scores tiny, and dividing by the total forces the answers to add to one. These raw scores are called **logits**.

A policy in RL is often exactly this: a model that takes a state and outputs a probability for each action.

## Step 7: a function that changes over time

Here is something that makes RL different from ordinary prediction. In a vending machine, button 3 always gives the same snack. But in RL, the "right" action changes as the agent learns and as the environment changes.

We write $\pi_\theta(a\mid s)$: the probability of action $a$ in state $s$, using a policy with knobs $\theta$. The little subscript $\theta$ reminds us that the rule has parameters we will change.

When we later meet PPO, the symbol $\pi_{\theta_{\text{old}}}$ means "the policy before this update" and $\pi_\theta$ means "the policy after". Keeping those two straight is essential.

## Step 8: function approximation

A **table** could store the value of every state. That works for four rooms, but not for a video game with billions of possible screen configurations. So we use a function: a recipe that produces a value for *any* state, even one never seen before.

This is called **function approximation**. It is the step from "memorise the answer" to "learn a rule". It gives us generalisation — the ability to handle new situations — but it also introduces error, because a rule that works on familiar states may be wrong elsewhere.

## A tiny experiment you can do

Write down five pairs: (1,3), (2,5), (3,7), (4,9), (5,11). Guess the rule. You will likely say "multiply by 2 and add 1". Now check: $2\times5+1=11$. Correct. You just did model fitting: you looked at input–output pairs, guessed parameters ($w=2$, $b=1$), and verified on a new case.

## Common misunderstandings

- "A model is a copy of reality." It is a simplification chosen for a purpose.
- "More parameters always means better." More knobs can memorise noise.
- "A probability output means the model is unsure because it knows it might be wrong." Often the number is just a calibration artefact.
- "The same input must always give the same output." For a *function* yes; for a stochastic policy we deliberately sample from the probabilities, so the action can differ while the probabilities stay fixed.

## Glossary

- **Function**: a consistent rule mapping inputs to outputs.
- **Model**: a function used to stand in for reality.
- **Parameter**: an adjustable knob inside a model.
- **Loss**: a number measuring how wrong the model is.
- **Softmax**: a way to turn scores into probabilities that add to 1.
- **Policy**: a model that maps states to action probabilities.
- **Function approximation**: using a rule instead of a lookup table.

## References

- The `gradient_descent` and `q_learning` experiments in this platform.
