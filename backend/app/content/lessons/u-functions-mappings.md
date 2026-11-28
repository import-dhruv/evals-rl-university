# Functions and mappings

## A. Intuition and first principles

A function is a reliable machine: the same input always gives the same output. It formalises models, metrics and policies. A function f from X to Y assigns exactly one y to each x. Injective means distinct inputs give distinct outputs

Before this idea, practitioners had to rely on ad-hoc rules that worked only on familiar cases. This concept gives a portable way to reason about new situations. Without it, later algorithms would have no common language. In real AI systems it appears whenever a model must choose, estimate or evaluate under uncertainty.

**Simplest possible example:** Check uniqueness of output, then classify injectivity and surjectivity.

## B. Mathematical foundations

**Formal definition.** surjective means every output is hit.

**Symbols.** f: function X,Y: domain/codomain x,y: elements

**Step-by-step derivation**

1. injective,surjective: properties

**Assumptions and boundary conditions.** Every equation here assumes the objects it mentions are well-defined (for example, probabilities sum to one and matrices have compatible shapes). Check these assumptions before applying the result; most implementation bugs are violated assumptions, not algebra errors.

**Common mathematical mistakes.** Assuming every relation is a function; confusing codomain with image.

## C. Computational understanding

f(x)=x^2 on integers: f(2)=f(-2) so not injective

Numerical stability matters: prefer log-space products, centred values and bounded ratios where possible. Store intermediate results so a single pass can be replayed.

## D. Implementation

```python
image nonnegative so not surjective onto integers. Hash map O(1) average lookup dense array O(1). def f(x): return x*x\
assert f(-2)==f(2)
```

Edge cases to test: empty inputs, zero denominators, terminal states, identical values, and a large random seed sweep. Compare against a closed-form or brute-force result on a tiny example.

## E. Experimental understanding

**Experiment design.** Measure lookup latency for dict versus list as domain grows.

Use at least five seeds, record a configuration manifest (data version, seed, code commit), report an effect size with a confidence interval, and include a baseline. Analyse failures individually before trusting the aggregate.

## F. Research perspective

**Foundational sources.** Halmos; standard algebra texts.

**Open questions.** When is a stochastic policy a function into distributions?

Distinguish established facts from empirical findings and interpretations. A result that holds in a tabular setting may fail with function approximation; always state the setting.

## G. Mastery assessment

1. **Conceptual.** Explain this idea to a curious beginner using your own analogy. Include the problem that existed before the idea and one real AI system that uses it.
2. **Mathematical.** Using the symbols listed above, reproduce the derivation step by step. State every assumption and identify one step that would fail if an assumption were violated.
3. **Computational and experimental.** Run or adapt the code above on the worked example. Design a controlled experiment with an independent variable, a dependent metric, a baseline and at least five seeds. Explain what result would falsify your expectation.

**Mastery criteria:** all three answers must contain substantive reasoning (40+ characters each), the code must run, and the experiment must be stored with its seed and configuration. Reading this page alone earns no mastery.
