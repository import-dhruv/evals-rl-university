# 11. Neural networks: tiny switches that learn

## A story to start

Imagine a huge wall of light switches. Each switch feeds the next row of switches through coloured wires. You shine a pattern of light on the first row — perhaps a picture of a cat — and after passing through many rows, one lamp at the end lights up: "cat".

How did the network know? It did not. Someone showed it thousands of pictures, and each time the wall adjusted its wires a tiny bit when it guessed wrong. After enough adjustments, the patterns that lead to "cat" became strong.

A neural network is exactly this: many small adjustable transformations stacked together.

## Step 1: one artificial neuron

A single neuron does three things:

1. Takes inputs $x_1, x_2, \dots$
2. Multiplies each by a **weight** $w_i$ and adds them up, plus a **bias** $b$: $z = \sum w_i x_i + b$.
3. Passes the sum through a **nonlinearity** $\sigma$: $y = \sigma(z)$.

The weighted sum is like a voting system: each input votes with strength $w_i$. The bias is a head start for the vote. The nonlinearity decides how strongly the neuron fires.

If we skipped the nonlinearity and stacked many layers, the whole thing would collapse into a single weighted sum — no more powerful than one neuron. Nonlinearity is what lets layers build complex ideas.

## Step 2: common nonlinearities

- **ReLU**: output the input if positive, else 0. Like a switch that only opens when the vote is positive.
- **Sigmoid**: squash any number into 0–1. Useful for probabilities.
- **Tanh**: squash into -1 to 1.

ReLU is popular because it is simple and trains quickly. Its weakness: if a neuron always gets negative input, its output is always zero and it may stop learning — a "dead ReLU".

## Step 3: layers build a hierarchy

In an image network:

- first layer detects edges,
- second combines edges into shapes,
- third combines shapes into eyes or ears,
- later layers combine those into "cat".

Nobody programmed these stages. They emerged because the training signal rewarded useful combinations. This is the magic of **representation learning**: the network learns its own features.

In RL, a network might take a game screen and internally learn "there is an enemy nearby" without anyone telling it that concept.

## Step 4: learning by backpropagation

Each weight should change by how much it contributed to the error. **Backpropagation** computes this efficiently:

1. Measure the error at the output (loss).
2. For the last layer, compute how each weight affected the error using the chain rule.
3. Pass the blame backwards layer by layer.
4. Nudge every weight in the direction that reduces the error.

This is gradient descent from chapter 4, applied through a chain of functions. The only new idea is reusing intermediate slopes so nothing is computed twice.

## Step 5: why RL is harder than supervised learning

In supervised learning, every example comes with a correct answer. In RL, the network gets a reward that may arrive much later and depends on other actions too.

So the "error" used for the actor is not "wrong label" but "advantage": how much better this action was than expected. The critic network learns to predict expected return, giving the actor a baseline. Training two networks that chase each other can be unstable — hence target networks, clipping and careful learning rates.

## Step 6: function approximation in RL

A table of values cannot scale to continuous states. A network approximates $V(s)$ or $Q(s,a)$ for any state. This generalisation is essential but dangerous: the network may be confidently wrong in states unlike its training data.

That is why evaluation must cover the states the agent will actually face, not only the easy ones it saw during training.

## Step 7: a tiny numerical example

One neuron with input $x=2$, weight $w=3$, bias $b=-1$, ReLU activation.

$z = 2\times3 -1 = 5$. ReLU(5)=5. Output 5.

Suppose target output is 3. Loss $(5-3)^2=4$. The slope of loss with respect to $z$ is $2(5-3)=4$ times ReLU slope 1. Slope with respect to $w$ is $4\times x = 8$. With learning rate 0.1, new weight $w=3-0.1\times8=2.2$. Next output: $2\times2.2-1=3.4$, loss 0.16. Better.

You just did one training step by hand.

## Step 8: practical checks

- Inspect input distributions; normalise them.
- Watch activation histograms for dead ReLUs.
- Check gradient norms for explosions.
- Use a small network first; add capacity only when needed.
- Verify that a tiny dataset can be overfit — if not, the pipeline is broken.

## A tiny experiment you can do

Build a "network" with one neuron and two inputs. Choose weights, compute outputs for three inputs by hand, then adjust weights once to reduce squared error. This is the whole training loop in miniature.

## Glossary

- **Weight**: adjustable strength of an input.
- **Bias**: adjustable offset.
- **Activation**: nonlinearity deciding how strongly a neuron fires.
- **Backpropagation**: chain rule through layers.
- **Representation learning**: discovering useful internal features automatically.

## References

- Goodfellow, Bengio & Courville, *Deep Learning*, Chapters 4–6.
