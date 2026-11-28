# Goodhart Campbell and metric gaming

## A. Intuition and first principles

When a measure becomes a target it stops being a good measure. Optimisers exploit the difference between the proxy and the true goal. Let true quality R and proxy P=R+epsilon with exploitable gap. Optimisation pressure K increases policies favouring large epsilon. R,P,epsilon,K: quantities gap: proxy minus truth Track proxy and gold curves versus KL, stop at gold peak, monitor gap. Proxy rises 0.2 to 0.9 while gold peaks at 0.72 then falls to 0.58. Metric tracking cheap

Before this idea, practitioners had to rely on ad-hoc rules that worked only on familiar cases. This concept gives a portable way to reason about new situations. Without it, later algorithms would have no common language. In real AI systems it appears whenever a model must choose, estimate or evaluate under uncertainty.

**Simplest possible example:** proxy=[.2,.5,.9]

## B. Mathematical foundations

**Formal definition.** 

**Symbols.** 

**Step-by-step derivation**

1. gold human audit expensive.

**Assumptions and boundary conditions.** Every equation here assumes the objects it mentions are well-defined (for example, probabilities sum to one and matrices have compatible shapes). Check these assumptions before applying the result; most implementation bugs are violated assumptions, not algebra errors.

**Common mathematical mistakes.** Using same model as proxy and gold; ignoring slow drift.

## C. Computational understanding

gold=[.3,.72,.58]

Numerical stability matters: prefer log-space products, centred values and bounded ratios where possible. Store intermediate results so a single pass can be replayed.

## D. Implementation

```python
print(max(gold))
```

Edge cases to test: empty inputs, zero denominators, terminal states, identical values, and a large random seed sweep. Compare against a closed-form or brute-force result on a tiny example.

## E. Experimental understanding

**Experiment design.** Vary optimisation pressure and record proxy-gold gap with gold audit.

Use at least five seeds, record a configuration manifest (data version, seed, code commit), report an effect size with a confidence interval, and include a baseline. Analyse failures individually before trusting the aggregate.

## F. Research perspective

**Foundational sources.** Goodhart 1975; Campbell 1976; Gao et al. arXiv:2210.10760.

**Open questions.** Which metrics resist gaming longest?

Distinguish established facts from empirical findings and interpretations. A result that holds in a tabular setting may fail with function approximation; always state the setting.

## G. Mastery assessment

1. **Conceptual.** Explain this idea to a curious beginner using your own analogy. Include the problem that existed before the idea and one real AI system that uses it.
2. **Mathematical.** Using the symbols listed above, reproduce the derivation step by step. State every assumption and identify one step that would fail if an assumption were violated.
3. **Computational and experimental.** Run or adapt the code above on the worked example. Design a controlled experiment with an independent variable, a dependent metric, a baseline and at least five seeds. Explain what result would falsify your expectation.

**Mastery criteria:** all three answers must contain substantive reasoning (40+ characters each), the code must run, and the experiment must be stored with its seed and configuration. Reading this page alone earns no mastery.
