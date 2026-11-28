# 4. Gradients: finding downhill in a foggy landscape

## A story to start

Imagine you are standing on a foggy hill at night with a torch that only lights your feet. You want to reach the bottom. You cannot see the whole hill, but you can feel which way the ground slopes under your boots.

So you take a small step in the steepest downhill direction. Then you feel again, and step again. Slowly you descend.

That is **gradient descent**. The hill is the **loss** (how wrong your model is). Your position is the set of **parameters** (the knobs). The slope under your feet is the **gradient**. How big a step you take is the **learning rate**.

Every training loop in this course is some version of this walk in the fog.

## Step 1: slope means "how much does y change when x changes?"

Take the simple rule $y = x^2$. At $x=3$, $y=9$. If you move to $x=3.1$, $y=9.61$. The output rose by 0.61 when the input rose by 0.1, so the slope is roughly $0.61/0.1 = 6.1$.

The exact slope at $x=3$ is 6. We write this as

$$
\frac{dy}{dx} = 2x,
$$

which is 6 when $x=3$. This is a **derivative**: a formula for the slope at any point.

A derivative answers: "if I nudge the input by a tiny amount, how much does the output change?" That is all. The scary notation is just shorthand for a tiny nudge.

## Step 2: two inputs, many slopes

Now suppose the loss depends on two knobs, $w$ and $b$. We need to know the slope in each direction:

- $\partial L/\partial w$: how loss changes when we nudge $w$
- $\partial L/\partial b$: how loss changes when we nudge $b$

These partial slopes gathered into a list are the **gradient**:

$$
\nabla L = \left(\frac{\partial L}{\partial w},\ \frac{\partial L}{\partial b}\right).
$$

A gradient is just a list of slopes — one per knob. It points uphill in the space of knobs. To go downhill we move in the opposite direction.

## Step 3: the update rule

The learning step is

$$
\theta_{\text{new}} = \theta_{\text{old}} - \eta\,\nabla L(\theta_{\text{old}}).
$$

Read it slowly:

- $\theta$ is the list of all knobs.
- $\nabla L(\theta)$ is the list of slopes at the current settings.
- $\eta$ (eta) is the learning rate — how big a step to take.
- The minus sign means "go down, not up".

If a slope is positive, increasing that knob increases loss, so we decrease the knob. If the slope is negative, we increase the knob. Each knob gets nudged according to its own slope.

## Step 4: choosing the step size

The learning rate is the most important practical choice.

- Too small: you take tiny steps and never reach the bottom before your time runs out.
- Too big: you step over the valley and land on the opposite slope, then jump back — bouncing forever or flying off.

Try $y=x^2$ starting at $x=4$ with slope $2x$:

- $\eta=0.1$: $x$ goes 4 → 3.2 → 2.56 → … smoothly toward 0.
- $\eta=0.6$: 4 → 1.6 → -0.32 → 0.128 → … it oscillates but still converges.
- $\eta=1.1$: 4 → -0.4 → 0.88 → -1.29 → … the steps grow and it diverges.

This is why practitioners watch loss curves. A smooth descent means the step size is reasonable; bouncing or exploding means it is too large.

## Step 5: the chain rule — gradients through layers

Suppose a model has two steps: first compute $z = wx$, then apply $y = z^2$. To know how loss changes with $w$, we need to pass through $z$:

$$
\frac{\partial y}{\partial w} = \frac{\partial y}{\partial z}\times\frac{\partial z}{\partial w} = (2z)\times x.
$$

That is the **chain rule**: multiply the slopes along the path. A neural network is a long chain of such steps, and **backpropagation** is just the chain rule applied from the end back to the start, reusing intermediate results so no slope is computed twice.

## Step 6: checking your gradient with finite differences

Here is a trick that catches most implementation bugs. To check the slope of $f$ at $x$:

$$
\text{slope} \approx \frac{f(x+\varepsilon)-f(x-\varepsilon)}{2\varepsilon},
$$

with $\varepsilon$ a tiny number like $10^{-5}$. This is literally "nudge right, nudge left, compare".

Compute the slope this way and compare it with your analytic derivative. If they differ by more than about $10^{-5}$ relative error, something is wrong. Professional researchers do this whenever they implement a new objective, including DPO and policy gradients.

## Step 7: why RL gradients are noisy

In ordinary supervised learning, you know the correct answer and compute a clean loss. In RL you only know a reward, often delayed and noisy. The "slope" you compute from one episode is a guess.

That is why RL training curves are jagged and why we average over many episodes and seeds. It is also why techniques like baselines, GAE, target networks and clipping exist: they reduce the noise or limit how far a bad gradient can throw you.

Noise does not make the gradient wrong on average. A noisy gradient can still point roughly downhill, and repeated small steps can still find the bottom. But large noisy steps are dangerous, which is another reason to keep learning rates modest.

## Step 8: local minima and saddles

The foggy-hill story has a catch: a real loss landscape is not one smooth bowl. It can have valleys, flat plateaus and saddle points. Following the local slope can lead you into a small dip that is not the lowest place overall.

In deep learning this turns out to be less catastrophic than once feared, because high-dimensional spaces have many downhill paths. But flat regions can slow learning, and sharp minima can generalise badly. Practical tricks like momentum, learning-rate warmup and Adam help navigate this terrain.

## A tiny experiment you can do

Take $f(x)=(x-2)^2$. Starting from $x=8$, do ten updates with $\eta=0.1$: each step subtract $0.1\times 2(x-2)$. Write down the numbers. Then repeat with $\eta=0.6$ and $\eta=1.2$. You will see convergence, oscillation and divergence with your own hands.

## Common misunderstandings

- "The gradient tells you the answer." It tells you the direction of improvement *right here*, not where the answer is.
- "Bigger learning rate means faster learning." Beyond a point it means instability.
- "A flat loss means the model is good." It may be stuck on a plateau.
- "Derivatives are only for mathematicians." They are just a precise way to describe "how much does this change if I nudge that".

## Glossary

- **Derivative**: slope of a function at a point.
- **Partial derivative**: slope with respect to one of several inputs.
- **Gradient**: the list of all partial derivatives.
- **Learning rate**: step size multiplier.
- **Backpropagation**: chain rule applied efficiently through a network.
- **Finite-difference check**: estimating a slope by nudging the input both ways.

## References

- The `gradient_descent` lesson and the numerical-gradient coding exercise in this platform.
