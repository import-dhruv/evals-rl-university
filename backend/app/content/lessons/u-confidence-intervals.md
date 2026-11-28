# Confidence intervals and bootstrap

## A. Intuition and first principles

A confidence interval is a range that covers the true value in a stated fraction of repeated experiments. It quantifies sampling uncertainty. Bootstrap resamples cases with replacement B times, recomputes statistic, uses empirical quantiles. B,n,alpha,quantile: bootstrap parameters resample: operation Resample, sort statistics, take alpha/2 and 1-alpha/2 quantiles. 100 cases with 80 correct gives interval roughly 0.71-0.87. Bootstrap O(B*n) analytic interval O(n).

Before this idea, practitioners had to rely on ad-hoc rules that worked only on familiar cases. This concept gives a portable way to reason about new situations. Without it, later algorithms would have no common language. In real AI systems it appears whenever a model must choose, estimate or evaluate under uncertainty.

**Simplest possible example:** xs=[1,0,1]*30

## B. Mathematical foundations

**Formal definition.** 

**Symbols.** 

**Step-by-step derivation**

1. import random

**Assumptions and boundary conditions.** Every equation here assumes the objects it mentions are well-defined (for example, probabilities sum to one and matrices have compatible shapes). Check these assumptions before applying the result; most implementation bugs are violated assumptions, not algebra errors.

**Common mathematical mistakes.** Interpreting interval as probability truth is inside; bootstrapping dependent samples.

## C. Computational understanding

m=sum(random.choices(xs,k=len(xs)))/len(xs)

Numerical stability matters: prefer log-space products, centred values and bounded ratios where possible. Store intermediate results so a single pass can be replayed.

## D. Implementation

```python
print(m)
```

Edge cases to test: empty inputs, zero denominators, terminal states, identical values, and a large random seed sweep. Compare against a closed-form or brute-force result on a tiny example.

## E. Experimental understanding

**Experiment design.** Compare bootstrap and normal-approximation intervals on imbalanced data.

Use at least five seeds, record a configuration manifest (data version, seed, code commit), report an effect size with a confidence interval, and include a baseline. Analyse failures individually before trusting the aggregate.

## F. Research perspective

**Foundational sources.** Efron and Tibshirani 1993.

**Open questions.** How build intervals for paired differences?

Distinguish established facts from empirical findings and interpretations. A result that holds in a tabular setting may fail with function approximation; always state the setting.

## G. Mastery assessment

1. **Conceptual.** Explain this idea to a curious beginner using your own analogy. Include the problem that existed before the idea and one real AI system that uses it.
2. **Mathematical.** Using the symbols listed above, reproduce the derivation step by step. State every assumption and identify one step that would fail if an assumption were violated.
3. **Computational and experimental.** Run or adapt the code above on the worked example. Design a controlled experiment with an independent variable, a dependent metric, a baseline and at least five seeds. Explain what result would falsify your expectation.

**Mastery criteria:** all three answers must contain substantive reasoning (40+ characters each), the code must run, and the experiment must be stored with its seed and configuration. Reading this page alone earns no mastery.
