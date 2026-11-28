# Sequences and series

## A. Intuition and first principles

A sequence is an ordered list a series is its sum. Returns, losses and gradient accumulations are sequences and series. Sequence maps natural numbers to values. Series sum_{k=0}^n a_k. Converges if partial sums approach a limit. a_k: term n: index S_n: partial sum limit: approached value Write partial sums, examine differences, apply convergence tests.

Before this idea, practitioners had to rely on ad-hoc rules that worked only on familiar cases. This concept gives a portable way to reason about new situations. Without it, later algorithms would have no common language. In real AI systems it appears whenever a model must choose, estimate or evaluate under uncertainty.

**Simplest possible example:** Partial sums O(n) closed form O(1) only under convergence conditions.

## B. Mathematical foundations

**Formal definition.** Geometric 0.9+0.09+... from k=1 sums to 9

**Symbols.** 

**Step-by-step derivation**

1. check indexing carefully.

**Assumptions and boundary conditions.** Every equation here assumes the objects it mentions are well-defined (for example, probabilities sum to one and matrices have compatible shapes). Check these assumptions before applying the result; most implementation bugs are violated assumptions, not algebra errors.

**Common mathematical mistakes.** Off-by-one indexing; geometric formula with ratio >=1.

## C. Computational understanding

terms=[0.9**k for k in range(1,20)]

Numerical stability matters: prefer log-space products, centred values and bounded ratios where possible. Store intermediate results so a single pass can be replayed.

## D. Implementation

```python
print(sum(terms))
```

Edge cases to test: empty inputs, zero denominators, terminal states, identical values, and a large random seed sweep. Compare against a closed-form or brute-force result on a tiny example.

## E. Experimental understanding

**Experiment design.** Vary truncation length and measure error against closed form.

Use at least five seeds, record a configuration manifest (data version, seed, code commit), report an effect size with a confidence interval, and include a baseline. Analyse failures individually before trusting the aggregate.

## F. Research perspective

**Foundational sources.** Stewart Calculus; Sutton and Barto on returns.

**Open questions.** How do infinite sums behave with unbounded rewards?

Distinguish established facts from empirical findings and interpretations. A result that holds in a tabular setting may fail with function approximation; always state the setting.

## G. Mastery assessment

1. **Conceptual.** Explain this idea to a curious beginner using your own analogy. Include the problem that existed before the idea and one real AI system that uses it.
2. **Mathematical.** Using the symbols listed above, reproduce the derivation step by step. State every assumption and identify one step that would fail if an assumption were violated.
3. **Computational and experimental.** Run or adapt the code above on the worked example. Design a controlled experiment with an independent variable, a dependent metric, a baseline and at least five seeds. Explain what result would falsify your expectation.

**Mastery criteria:** all three answers must contain substantive reasoning (40+ characters each), the code must run, and the experiment must be stored with its seed and configuration. Reading this page alone earns no mastery.
