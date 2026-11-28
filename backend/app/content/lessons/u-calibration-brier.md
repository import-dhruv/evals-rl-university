# Calibration Brier score and log loss

## A. Intuition and first principles

A calibrated model's stated confidence matches empirical accuracy. Brier score and log loss measure probabilistic quality.

Before this idea, practitioners had to rely on ad-hoc rules that worked only on familiar cases. This concept gives a portable way to reason about new situations. Without it, later algorithms would have no common language. In real AI systems it appears whenever a model must choose, estimate or evaluate under uncertainty.

**Simplest possible example:** A model predicting 0.7 should be right about 70% of the time in that bin. O(n) binning extra O(n).

## B. Mathematical foundations

**Formal definition.** Brier=(1/N) sum (p_i-y_i)^2. Log loss=-(1/N) sum y log p+(1-y) log(1-p).

**Symbols.** p_i,y_i,N: probabilities and labels score: proper scoring rule

**Step-by-step derivation**

1. Bin predictions by confidence, compare with accuracy, compute scores.

**Assumptions and boundary conditions.** Every equation here assumes the objects it mentions are well-defined (for example, probabilities sum to one and matrices have compatible shapes). Check these assumptions before applying the result; most implementation bugs are violated assumptions, not algebra errors.

**Common mathematical mistakes.** Accuracy vs calibration confusion; estimating calibration on tiny bins.

## C. Computational understanding

import math

Numerical stability matters: prefer log-space products, centred values and bounded ratios where possible. Store intermediate results so a single pass can be replayed.

## D. Implementation

```python
print(-(1*math.log(.7)+0*math.log(.3)))
```

Edge cases to test: empty inputs, zero denominators, terminal states, identical values, and a large random seed sweep. Compare against a closed-form or brute-force result on a tiny example.

## E. Experimental understanding

**Experiment design.** Reliability diagram and Brier score before and after temperature scaling.

Use at least five seeds, record a configuration manifest (data version, seed, code commit), report an effect size with a confidence interval, and include a baseline. Analyse failures individually before trusting the aggregate.

## F. Research perspective

**Foundational sources.** Guo et al. 2017 calibration; Brier 1950.

**Open questions.** Are LLM verbalised confidences calibrated?

Distinguish established facts from empirical findings and interpretations. A result that holds in a tabular setting may fail with function approximation; always state the setting.

## G. Mastery assessment

1. **Conceptual.** Explain this idea to a curious beginner using your own analogy. Include the problem that existed before the idea and one real AI system that uses it.
2. **Mathematical.** Using the symbols listed above, reproduce the derivation step by step. State every assumption and identify one step that would fail if an assumption were violated.
3. **Computational and experimental.** Run or adapt the code above on the worked example. Design a controlled experiment with an independent variable, a dependent metric, a baseline and at least five seeds. Explain what result would falsify your expectation.

**Mastery criteria:** all three answers must contain substantive reasoning (40+ characters each), the code must run, and the experiment must be stored with its seed and configuration. Reading this page alone earns no mastery.
