# Partial derivatives

## A. Intuition and first principles

With many inputs, a partial derivative moves one input while holding others still. Every parameter update uses partials.

Before this idea, practitioners had to rely on ad-hoc rules that worked only on familiar cases. This concept gives a portable way to reason about new situations. Without it, later algorithms would have no common language. In real AI systems it appears whenever a model must choose, estimate or evaluate under uncertainty.

**Simplest possible example:** Fix variables except one, differentiate, repeat.

## B. Mathematical foundations

**Formal definition.** partial f/partial x_i is the derivative with other coordinates fixed.

**Symbols.** f: multivariable function x_i: coordinate

**Step-by-step derivation**

1. others fixed: assumption

**Assumptions and boundary conditions.** Every equation here assumes the objects it mentions are well-defined (for example, probabilities sum to one and matrices have compatible shapes). Check these assumptions before applying the result; most implementation bugs are violated assumptions, not algebra errors.

**Common mathematical mistakes.** Moving several variables at once; forgetting held-fixed assumption.

## C. Computational understanding

f(x,y)=xy+2x: partial wrt x is y+2, wrt y is x

Numerical stability matters: prefer log-space products, centred values and bounded ratios where possible. Store intermediate results so a single pass can be replayed.

## D. Implementation

```python
at (3,4) they are 6 and 3. Finite differences O(d) evaluations backprop about one pass. def grad_fd(f,x,h=1e-5):\
    return [(f([v+h if j==i else v for j,v in enumerate(x)])-f([v-h if j==i else v for j,v in enumerate(x)]))/(2*h) for i in range(len(x))]
```

Edge cases to test: empty inputs, zero denominators, terminal states, identical values, and a large random seed sweep. Compare against a closed-form or brute-force result on a tiny example.

## E. Experimental understanding

**Experiment design.** Compare finite-difference and analytic gradients on a quadratic as dimension grows.

Use at least five seeds, record a configuration manifest (data version, seed, code commit), report an effect size with a confidence interval, and include a baseline. Analyse failures individually before trusting the aggregate.

## F. Research perspective

**Foundational sources.** Stewart Calculus.

**Open questions.** How to differentiate discrete hyperparameters?

Distinguish established facts from empirical findings and interpretations. A result that holds in a tabular setting may fail with function approximation; always state the setting.

## G. Mastery assessment

1. **Conceptual.** Explain this idea to a curious beginner using your own analogy. Include the problem that existed before the idea and one real AI system that uses it.
2. **Mathematical.** Using the symbols listed above, reproduce the derivation step by step. State every assumption and identify one step that would fail if an assumption were violated.
3. **Computational and experimental.** Run or adapt the code above on the worked example. Design a controlled experiment with an independent variable, a dependent metric, a baseline and at least five seeds. Explain what result would falsify your expectation.

**Mastery criteria:** all three answers must contain substantive reasoning (40+ characters each), the code must run, and the experiment must be stored with its seed and configuration. Reading this page alone earns no mastery.
