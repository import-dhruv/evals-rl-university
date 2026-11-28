# Trajectory analysis and first divergence

## A. Intuition and first principles

Trajectory analysis finds where a failed run first diverged from a successful one. It turns a binary failure into a localisable bug. Compare tau_fail and tau_success step by step first divergence index d identifies decision to inspect. tau,d,divergence,cluster: analysis objects replay: capability Log trajectories with seeds, align by step, find d, cluster failures. 40% of failures share a bad tool choice at step 3 fixing it raises success 8 points. Alignment O(steps) per pair

Before this idea, practitioners had to rely on ad-hoc rules that worked only on familiar cases. This concept gives a portable way to reason about new situations. Without it, later algorithms would have no common language. In real AI systems it appears whenever a model must choose, estimate or evaluate under uncertainty.

**Simplest possible example:** a=[1,2,3,4]

## B. Mathematical foundations

**Formal definition.** 

**Symbols.** 

**Step-by-step derivation**

1. clustering O(failures).

**Assumptions and boundary conditions.** Every equation here assumes the objects it mentions are well-defined (for example, probabilities sum to one and matrices have compatible shapes). Check these assumptions before applying the result; most implementation bugs are violated assumptions, not algebra errors.

**Common mathematical mistakes.** Comparing different task lengths; ignoring recovery after divergence.

## C. Computational understanding

b=[1,2,9,4]

Numerical stability matters: prefer log-space products, centred values and bounded ratios where possible. Store intermediate results so a single pass can be replayed.

## D. Implementation

```python
print(next(i for i,(x,y) in enumerate(zip(a,b)) if x!=y))
```

Edge cases to test: empty inputs, zero denominators, terminal states, identical values, and a large random seed sweep. Compare against a closed-form or brute-force result on a tiny example.

## E. Experimental understanding

**Experiment design.** Cluster 100 failed runs by first divergence and measure cluster sizes.

Use at least five seeds, record a configuration manifest (data version, seed, code commit), report an effect size with a confidence interval, and include a baseline. Analyse failures individually before trusting the aggregate.

## F. Research perspective

**Foundational sources.** SWE-bench; WebArena arXiv:2307.13854.

**Open questions.** Can first divergence be automated reliably?

Distinguish established facts from empirical findings and interpretations. A result that holds in a tabular setting may fail with function approximation; always state the setting.

## G. Mastery assessment

1. **Conceptual.** Explain this idea to a curious beginner using your own analogy. Include the problem that existed before the idea and one real AI system that uses it.
2. **Mathematical.** Using the symbols listed above, reproduce the derivation step by step. State every assumption and identify one step that would fail if an assumption were violated.
3. **Computational and experimental.** Run or adapt the code above on the worked example. Design a controlled experiment with an independent variable, a dependent metric, a baseline and at least five seeds. Explain what result would falsify your expectation.

**Mastery criteria:** all three answers must contain substantive reasoning (40+ characters each), the code must run, and the experiment must be stored with its seed and configuration. Reading this page alone earns no mastery.
