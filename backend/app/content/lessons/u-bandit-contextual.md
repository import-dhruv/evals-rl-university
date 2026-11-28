# Contextual bandits

## A. Intuition and first principles

Contextual bandits use side information before choosing an action, as recommender systems do. They bridge supervised learning and RL. Given context x, choose a to maximise E[r|x,a]. LinUCB scores x^T theta_a + bonus. x,a,theta_a,bonus: objects context: observation Build context features, fit linear reward models, explore with confidence.

Before this idea, practitioners had to rely on ad-hoc rules that worked only on familiar cases. This concept gives a portable way to reason about new situations. Without it, later algorithms would have no common language. In real AI systems it appears whenever a model must choose, estimate or evaluate under uncertainty.

**Simplest possible example:** O(d^2) per update for LinUCB O(d) prediction.

## B. Mathematical foundations

**Formal definition.** User context changes which article is best

**Symbols.** 

**Step-by-step derivation**

1. a single global best arm is wrong.

**Assumptions and boundary conditions.** Every equation here assumes the objects it mentions are well-defined (for example, probabilities sum to one and matrices have compatible shapes). Check these assumptions before applying the result; most implementation bugs are violated assumptions, not algebra errors.

**Common mathematical mistakes.** Logging no propensity; treating context as action.

## C. Computational understanding

import numpy as np

Numerical stability matters: prefer log-space products, centred values and bounded ratios where possible. Store intermediate results so a single pass can be replayed.

## D. Implementation

```python
print(np.array([1,2])@np.array([.5,.2]))
```

Edge cases to test: empty inputs, zero denominators, terminal states, identical values, and a large random seed sweep. Compare against a closed-form or brute-force result on a tiny example.

## E. Experimental understanding

**Experiment design.** Compare LinUCB and epsilon-greedy on a synthetic contextual reward dataset.

Use at least five seeds, record a configuration manifest (data version, seed, code commit), report an effect size with a confidence interval, and include a baseline. Analyse failures individually before trusting the aggregate.

## F. Research perspective

**Foundational sources.** Lattimore and Szepesvari; Li et al. contextual bandits 2010.

**Open questions.** How evaluate contextual bandits offline?

Distinguish established facts from empirical findings and interpretations. A result that holds in a tabular setting may fail with function approximation; always state the setting.

## G. Mastery assessment

1. **Conceptual.** Explain this idea to a curious beginner using your own analogy. Include the problem that existed before the idea and one real AI system that uses it.
2. **Mathematical.** Using the symbols listed above, reproduce the derivation step by step. State every assumption and identify one step that would fail if an assumption were violated.
3. **Computational and experimental.** Run or adapt the code above on the worked example. Design a controlled experiment with an independent variable, a dependent metric, a baseline and at least five seeds. Explain what result would falsify your expectation.

**Mastery criteria:** all three answers must contain substantive reasoning (40+ characters each), the code must run, and the experiment must be stored with its seed and configuration. Reading this page alone earns no mastery.
