# CI/CD and regression gates for evals

## A. Intuition and first principles

Evaluation gates in CI block changes that degrade quality. They use paired tests and pre-registered thresholds rather than raw score comparisons. Gate: no significant cohort regression, overall not below baseline, manifests equal.

Before this idea, practitioners had to rely on ad-hoc rules that worked only on familiar cases. This concept gives a portable way to reason about new situations. Without it, later algorithms would have no common language. In real AI systems it appears whenever a model must choose, estimate or evaluate under uncertainty.

**Simplest possible example:** Evaluation gates in CI block changes that degrade quality. They use paired tests and pre-registered thresholds rather than raw score comparisons. Gate: no significant cohort regression, overall not below baseline, manifests equal.

## B. Mathematical foundations

**Formal definition.** 

**Symbols.** 

**Step-by-step derivation**

1. State the definition.
2. Substitute the assumptions.
3. Simplify and interpret.

**Assumptions and boundary conditions.** Every equation here assumes the objects it mentions are well-defined (for example, probabilities sum to one and matrices have compatible shapes). Check these assumptions before applying the result; most implementation bugs are violated assumptions, not algebra errors.

**Common mathematical mistakes.** Gating on point estimate; testing only on main after merge.

## C. Computational understanding



Numerical stability matters: prefer log-space products, centred values and bounded ratios where possible. Store intermediate results so a single pass can be replayed.

## D. Implementation

```python
Evaluation gates in CI block changes that degrade quality. They use paired tests and pre-registered thresholds rather than raw score comparisons. Gate: no significant cohort regression, overall not below baseline, manifests equal. baseline,candidate,paired test,cohort,gate: objects Fast suite on PR, full nightly suite. Candidate improves overall by .4 but degrades hard cohort by 3.2 with p=.0003: blocked. Fast suite O(small n) nightly O(large n). if mcnemar(base,cand).p<alpha and cand.worse: block()
```

Edge cases to test: empty inputs, zero denominators, terminal states, identical values, and a large random seed sweep. Compare against a closed-form or brute-force result on a tiny example.

## E. Experimental understanding

**Experiment design.** Simulate releases with injected regressions and measure gate detection rate.

Use at least five seeds, record a configuration manifest (data version, seed, code commit), report an effect size with a confidence interval, and include a baseline. Analyse failures individually before trusting the aggregate.

## F. Research perspective

**Foundational sources.** GitHub Actions docs; Dietterich 1998.

**Open questions.** How gate non-deterministic judge-based evals?

Distinguish established facts from empirical findings and interpretations. A result that holds in a tabular setting may fail with function approximation; always state the setting.

## G. Mastery assessment

1. **Conceptual.** Explain this idea to a curious beginner using your own analogy. Include the problem that existed before the idea and one real AI system that uses it.
2. **Mathematical.** Using the symbols listed above, reproduce the derivation step by step. State every assumption and identify one step that would fail if an assumption were violated.
3. **Computational and experimental.** Run or adapt the code above on the worked example. Design a controlled experiment with an independent variable, a dependent metric, a baseline and at least five seeds. Explain what result would falsify your expectation.

**Mastery criteria:** all three answers must contain substantive reasoning (40+ characters each), the code must run, and the experiment must be stored with its seed and configuration. Reading this page alone earns no mastery.
