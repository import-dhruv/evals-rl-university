# Reasoning and math evaluation

## A. Intuition and first principles

Reasoning evaluation checks whether a chain of steps reaches a correct answer, not just whether the final string matches. Outcome accuracy and process accuracy are distinct. pass@k estimates probability at least one of k samples is correct. outcome,process,pass@k,samples: quantities verifier Normalise final answer, verify with symbolic tool, report pass@1 and pass@k. Symbolic equivalence accepts 1/2 and 0.5 exact string match would reject one.

Before this idea, practitioners had to rely on ad-hoc rules that worked only on familiar cases. This concept gives a portable way to reason about new situations. Without it, later algorithms would have no common language. In real AI systems it appears whenever a model must choose, estimate or evaluate under uncertainty.

**Simplest possible example:** symbolic check cheap.

## B. Mathematical foundations

**Formal definition.** 

**Symbols.** 

**Step-by-step derivation**

1. O(k) sample cost

**Assumptions and boundary conditions.** Every equation here assumes the objects it mentions are well-defined (for example, probabilities sum to one and matrices have compatible shapes). Check these assumptions before applying the result; most implementation bugs are violated assumptions, not algebra errors.

**Common mathematical mistakes.** Verifier bugs; treating verbosity as reasoning.

## C. Computational understanding

import sympy

Numerical stability matters: prefer log-space products, centred values and bounded ratios where possible. Store intermediate results so a single pass can be replayed.

## D. Implementation

```python
print(sympy.simplify(sympy.Rational(1,2)-0.5)==0)
```

Edge cases to test: empty inputs, zero denominators, terminal states, identical values, and a large random seed sweep. Compare against a closed-form or brute-force result on a tiny example.

## E. Experimental understanding

**Experiment design.** Compare pass@1 and pass@k at fixed inference budget across models.

Use at least five seeds, record a configuration manifest (data version, seed, code commit), report an effect size with a confidence interval, and include a baseline. Analyse failures individually before trusting the aggregate.

## F. Research perspective

**Foundational sources.** Cobbe et al. arXiv:2110.14168; DeepSeekMath arXiv:2402.03300.

**Open questions.** How design reasoning evals resistant to answer leakage?

Distinguish established facts from empirical findings and interpretations. A result that holds in a tabular setting may fail with function approximation; always state the setting.

## G. Mastery assessment

1. **Conceptual.** Explain this idea to a curious beginner using your own analogy. Include the problem that existed before the idea and one real AI system that uses it.
2. **Mathematical.** Using the symbols listed above, reproduce the derivation step by step. State every assumption and identify one step that would fail if an assumption were violated.
3. **Computational and experimental.** Run or adapt the code above on the worked example. Design a controlled experiment with an independent variable, a dependent metric, a baseline and at least five seeds. Explain what result would falsify your expectation.

**Mastery criteria:** all three answers must contain substantive reasoning (40+ characters each), the code must run, and the experiment must be stored with its seed and configuration. Reading this page alone earns no mastery.
