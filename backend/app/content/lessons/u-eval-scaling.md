# Evaluation scaling laws and cost allocation

## A. Intuition and first principles

Evaluation has a cost-quality frontier: more cases, judges and seeds reduce uncertainty but cost money. Scaling laws guide allocation. Error falls roughly as 1/sqrt(n_effective)

Before this idea, practitioners had to rely on ad-hoc rules that worked only on familiar cases. This concept gives a portable way to reason about new situations. Without it, later algorithms would have no common language. In real AI systems it appears whenever a model must choose, estimate or evaluate under uncertainty.

**Simplest possible example:** Evaluation has a cost-quality frontier: more cases, judges and seeds reduce uncertainty but cost money. Scaling laws guide allocation. Error falls roughly as 1/sqrt(n_effective)

## B. Mathematical foundations

**Formal definition.** 

**Symbols.** 

**Step-by-step derivation**

1. State the definition.
2. Substitute the assumptions.
3. Simplify and interpret.

**Assumptions and boundary conditions.** Every equation here assumes the objects it mentions are well-defined (for example, probabilities sum to one and matrices have compatible shapes). Check these assumptions before applying the result; most implementation bugs are violated assumptions, not algebra errors.

**Common mathematical mistakes.** Spending equally on all components; ignoring correlation.

## C. Computational understanding



Numerical stability matters: prefer log-space products, centred values and bounded ratios where possible. Store intermediate results so a single pass can be replayed.

## D. Implementation

```python
Evaluation has a cost-quality frontier: more cases, judges and seeds reduce uncertainty but cost money. Scaling laws guide allocation. Error falls roughly as 1/sqrt(n_effective) effective n drops with correlated judges and cases. n_effective,error,cost,frontier: quantities allocate: decision Plot uncertainty versus spend, allocate to largest variance component. If judge variance dominates, buying more cases barely helps. Sweep O(budget levels) cheap arithmetic. print(1/(100**.5))
```

Edge cases to test: empty inputs, zero denominators, terminal states, identical values, and a large random seed sweep. Compare against a closed-form or brute-force result on a tiny example.

## E. Experimental understanding

**Experiment design.** Allocate a fixed budget across cases, seeds and judges and compare final CI width.

Use at least five seeds, record a configuration manifest (data version, seed, code commit), report an effect size with a confidence interval, and include a baseline. Analyse failures individually before trusting the aggregate.

## F. Research perspective

**Foundational sources.** Sculley et al. 2015; Zheng et al. 2023.

**Open questions.** How do eval scaling laws change with adaptive testing?

Distinguish established facts from empirical findings and interpretations. A result that holds in a tabular setting may fail with function approximation; always state the setting.

## G. Mastery assessment

1. **Conceptual.** Explain this idea to a curious beginner using your own analogy. Include the problem that existed before the idea and one real AI system that uses it.
2. **Mathematical.** Using the symbols listed above, reproduce the derivation step by step. State every assumption and identify one step that would fail if an assumption were violated.
3. **Computational and experimental.** Run or adapt the code above on the worked example. Design a controlled experiment with an independent variable, a dependent metric, a baseline and at least five seeds. Explain what result would falsify your expectation.

**Mastery criteria:** all three answers must contain substantive reasoning (40+ characters each), the code must run, and the experiment must be stored with its seed and configuration. Reading this page alone earns no mastery.
