# Benchmark saturation and retirement

## A. Intuition and first principles

Saturation occurs when most systems score near the ceiling and the benchmark cannot discriminate. It is a lifecycle event, not a success. Discrimination D=(top-second)/sqrt(var_top+var_second) IRT information where models sit.

Before this idea, practitioners had to rely on ad-hoc rules that worked only on familiar cases. This concept gives a portable way to reason about new situations. Without it, later algorithms would have no common language. In real AI systems it appears whenever a model must choose, estimate or evaluate under uncertainty.

**Simplest possible example:** Top two differ 0.3 points with interval 1.2: ranking meaningless. Bootstrap O(B*n) IRT fitting O(n*models).

## B. Mathematical foundations

**Formal definition.** 

**Symbols.** D,ceiling,IRT,information: measures

**Step-by-step derivation**

1. Define retirement threshold, monitor scores, add harder items or retire.

**Assumptions and boundary conditions.** Every equation here assumes the objects it mentions are well-defined (for example, probabilities sum to one and matrices have compatible shapes). Check these assumptions before applying the result; most implementation bugs are violated assumptions, not algebra errors.

**Common mathematical mistakes.** Reporting decimal gaps on saturated sets; silently replacing items.

## C. Computational understanding

D=0.3/1.2

Numerical stability matters: prefer log-space products, centred values and bounded ratios where possible. Store intermediate results so a single pass can be replayed.

## D. Implementation

```python
print(D)
```

Edge cases to test: empty inputs, zero denominators, terminal states, identical values, and a large random seed sweep. Compare against a closed-form or brute-force result on a tiny example.

## E. Experimental understanding

**Experiment design.** Track D over releases and decide when to retire a benchmark.

Use at least five seeds, record a configuration manifest (data version, seed, code commit), report an effect size with a confidence interval, and include a baseline. Analyse failures individually before trusting the aggregate.

## F. Research perspective

**Foundational sources.** HELM arXiv:2211.09110.

**Open questions.** How build benchmarks that age gracefully?

Distinguish established facts from empirical findings and interpretations. A result that holds in a tabular setting may fail with function approximation; always state the setting.

## G. Mastery assessment

1. **Conceptual.** Explain this idea to a curious beginner using your own analogy. Include the problem that existed before the idea and one real AI system that uses it.
2. **Mathematical.** Using the symbols listed above, reproduce the derivation step by step. State every assumption and identify one step that would fail if an assumption were violated.
3. **Computational and experimental.** Run or adapt the code above on the worked example. Design a controlled experiment with an independent variable, a dependent metric, a baseline and at least five seeds. Explain what result would falsify your expectation.

**Mastery criteria:** all three answers must contain substantive reasoning (40+ characters each), the code must run, and the experiment must be stored with its seed and configuration. Reading this page alone earns no mastery.
