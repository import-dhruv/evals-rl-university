# Jacobians and Hessians

## A. Intuition and first principles

A Jacobian collects first derivatives of vector outputs a Hessian collects second derivatives of a scalar. They describe motion and curvature. For f:R^n->R^m, J_ij=partial f_i/partial x_j. H_ij=partial^2 L/partial x_i partial x_j. J,H: matrices f_i: output x_j: input Differentiate each output by each input Hessian differentiates gradients again. f(x,y)=(xy,x+y): J=[[y,x],[1,1]] at (2,3) [[3,2],[1,1]]. Jacobian m*n

Before this idea, practitioners had to rely on ad-hoc rules that worked only on familiar cases. This concept gives a portable way to reason about new situations. Without it, later algorithms would have no common language. In real AI systems it appears whenever a model must choose, estimate or evaluate under uncertainty.

**Simplest possible example:** import numpy as np

## B. Mathematical foundations

**Formal definition.** 

**Symbols.** 

**Step-by-step derivation**

1. Hessian n*n often too large for millions of parameters.

**Assumptions and boundary conditions.** Every equation here assumes the objects it mentions are well-defined (for example, probabilities sum to one and matrices have compatible shapes). Check these assumptions before applying the result; most implementation bugs are violated assumptions, not algebra errors.

**Common mathematical mistakes.** Confusing Jacobian with gradient; assuming PSD without check.

## C. Computational understanding

J=np.array([[3.,2.],[1.,1.]])

Numerical stability matters: prefer log-space products, centred values and bounded ratios where possible. Store intermediate results so a single pass can be replayed.

## D. Implementation

```python
print(J@np.array([.1,.2]))
```

Edge cases to test: empty inputs, zero denominators, terminal states, identical values, and a large random seed sweep. Compare against a closed-form or brute-force result on a tiny example.

## E. Experimental understanding

**Experiment design.** Compare stored Hessian and Hessian-vector products as dimension grows.

Use at least five seeds, record a configuration manifest (data version, seed, code commit), report an effect size with a confidence interval, and include a baseline. Analyse failures individually before trusting the aggregate.

## F. Research perspective

**Foundational sources.** Stewart; Nocedal and Wright.

**Open questions.** Can curvature be approximated cheaply at LLM scale?

Distinguish established facts from empirical findings and interpretations. A result that holds in a tabular setting may fail with function approximation; always state the setting.

## G. Mastery assessment

1. **Conceptual.** Explain this idea to a curious beginner using your own analogy. Include the problem that existed before the idea and one real AI system that uses it.
2. **Mathematical.** Using the symbols listed above, reproduce the derivation step by step. State every assumption and identify one step that would fail if an assumption were violated.
3. **Computational and experimental.** Run or adapt the code above on the worked example. Design a controlled experiment with an independent variable, a dependent metric, a baseline and at least five seeds. Explain what result would falsify your expectation.

**Mastery criteria:** all three answers must contain substantive reasoning (40+ characters each), the code must run, and the experiment must be stored with its seed and configuration. Reading this page alone earns no mastery.
