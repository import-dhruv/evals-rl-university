# Numerical methods and stability

## A. Intuition and first principles

Computers approximate reals. Numerical methods study how approximations fail and how to avoid it. logsumexp(x)=m+log sum exp(x-m), m=max x. Centre values to avoid cancellation. x,m,exp,log,ulp Subtract max, exponentiate, sum, add log. Softmax [1000,1001] naive overflows centred gives (.269,.731). O(n) stable softmax naive can overflow.

Before this idea, practitioners had to rely on ad-hoc rules that worked only on familiar cases. This concept gives a portable way to reason about new situations. Without it, later algorithms would have no common language. In real AI systems it appears whenever a model must choose, estimate or evaluate under uncertainty.

**Simplest possible example:** x=np.array([1000.,1001.])

## B. Mathematical foundations

**Formal definition.** 

**Symbols.** 

**Step-by-step derivation**

1. import numpy as np

**Assumptions and boundary conditions.** Every equation here assumes the objects it mentions are well-defined (for example, probabilities sum to one and matrices have compatible shapes). Check these assumptions before applying the result; most implementation bugs are violated assumptions, not algebra errors.

**Common mathematical mistakes.** Float32 accumulations; divide by near-zero variance.

## C. Computational understanding

e=np.exp(x-x.max())

Numerical stability matters: prefer log-space products, centred values and bounded ratios where possible. Store intermediate results so a single pass can be replayed.

## D. Implementation

```python
print(e/e.sum())
```

Edge cases to test: empty inputs, zero denominators, terminal states, identical values, and a large random seed sweep. Compare against a closed-form or brute-force result on a tiny example.

## E. Experimental understanding

**Experiment design.** Compare naive and stable softmax across magnitudes.

Use at least five seeds, record a configuration manifest (data version, seed, code commit), report an effect size with a confidence interval, and include a baseline. Analyse failures individually before trusting the aggregate.

## F. Research perspective

**Foundational sources.** Higham Accuracy and Stability.

**Open questions.** Which RL quantities need log space?

Distinguish established facts from empirical findings and interpretations. A result that holds in a tabular setting may fail with function approximation; always state the setting.

## G. Mastery assessment

1. **Conceptual.** Explain this idea to a curious beginner using your own analogy. Include the problem that existed before the idea and one real AI system that uses it.
2. **Mathematical.** Using the symbols listed above, reproduce the derivation step by step. State every assumption and identify one step that would fail if an assumption were violated.
3. **Computational and experimental.** Run or adapt the code above on the worked example. Design a controlled experiment with an independent variable, a dependent metric, a baseline and at least five seeds. Explain what result would falsify your expectation.

**Mastery criteria:** all three answers must contain substantive reasoning (40+ characters each), the code must run, and the experiment must be stored with its seed and configuration. Reading this page alone earns no mastery.
