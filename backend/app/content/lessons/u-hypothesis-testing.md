# Hypothesis testing and p-values

## A. Intuition and first principles

A test asks if data would be surprising under a default explanation. It is statistical proof by contradiction, not proof your idea is true. Null H0, alternative H1, statistic T, p=P(T as extreme|H0) reject if p<alpha preset. H0,H1,T,p,alpha: quantities State H0 before data, choose T, compute p, compare alpha.

Before this idea, practitioners had to rely on ad-hoc rules that worked only on familiar cases. This concept gives a portable way to reason about new situations. Without it, later algorithms would have no common language. In real AI systems it appears whenever a model must choose, estimate or evaluate under uncertainty.

**Simplest possible example:** analytic cheaper with assumptions.

## B. Mathematical foundations

**Formal definition.** McNemar b=8,c=0 gives p=2/256=.0078 so reject at .05.

**Symbols.** 

**Step-by-step derivation**

1. Permutation O(B) shuffles

**Assumptions and boundary conditions.** Every equation here assumes the objects it mentions are well-defined (for example, probabilities sum to one and matrices have compatible shapes). Check these assumptions before applying the result; most implementation bugs are violated assumptions, not algebra errors.

**Common mathematical mistakes.** p interpreted as probability H0 true; alpha chosen after data.

## C. Computational understanding

import math

Numerical stability matters: prefer log-space products, centred values and bounded ratios where possible. Store intermediate results so a single pass can be replayed.

## D. Implementation

```python
print(2*sum(math.comb(8,i) for i in range(1))/2**8)
```

Edge cases to test: empty inputs, zero denominators, terminal states, identical values, and a large random seed sweep. Compare against a closed-form or brute-force result on a tiny example.

## E. Experimental understanding

**Experiment design.** Compare analytic and permutation p-values on paired data.

Use at least five seeds, record a configuration manifest (data version, seed, code commit), report an effect size with a confidence interval, and include a baseline. Analyse failures individually before trusting the aggregate.

## F. Research perspective

**Foundational sources.** Casella Berger; Dietterich 1998.

**Open questions.** How handle dozens of leaderboard tests?

Distinguish established facts from empirical findings and interpretations. A result that holds in a tabular setting may fail with function approximation; always state the setting.

## G. Mastery assessment

1. **Conceptual.** Explain this idea to a curious beginner using your own analogy. Include the problem that existed before the idea and one real AI system that uses it.
2. **Mathematical.** Using the symbols listed above, reproduce the derivation step by step. State every assumption and identify one step that would fail if an assumption were violated.
3. **Computational and experimental.** Run or adapt the code above on the worked example. Design a controlled experiment with an independent variable, a dependent metric, a baseline and at least five seeds. Explain what result would falsify your expectation.

**Mastery criteria:** all three answers must contain substantive reasoning (40+ characters each), the code must run, and the experiment must be stored with its seed and configuration. Reading this page alone earns no mastery.
