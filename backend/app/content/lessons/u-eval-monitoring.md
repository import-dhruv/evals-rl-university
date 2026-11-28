# Production monitoring and drift

## A. Intuition and first principles

Monitoring tracks quality after deployment, where live inputs differ from offline sets. It detects that the offline ruler no longer fits.

Before this idea, practitioners had to rely on ad-hoc rules that worked only on familiar cases. This concept gives a portable way to reason about new situations. Without it, later algorithms would have no common language. In real AI systems it appears whenever a model must choose, estimate or evaluate under uncertainty.

**Simplest possible example:** Monitoring tracks quality after deployment, where live inputs differ from offline sets. It detects that the offline ruler no longer fits. PSI=sum(p_live-p_ref)log(p_live/p_ref)

## B. Mathematical foundations

**Formal definition.** PSI=sum(p_live-p_ref)log(p_live/p_ref)

**Symbols.** 

**Step-by-step derivation**

1. State the definition.
2. Substitute the assumptions.
3. Simplify and interpret.

**Assumptions and boundary conditions.** Every equation here assumes the objects it mentions are well-defined (for example, probabilities sum to one and matrices have compatible shapes). Check these assumptions before applying the result; most implementation bugs are violated assumptions, not algebra errors.

**Common mathematical mistakes.** Alerting on single points; using latency as quality proxy.

## C. Computational understanding



Numerical stability matters: prefer log-space products, centred values and bounded ratios where possible. Store intermediate results so a single pass can be replayed.

## D. Implementation

```python
control charts on proxy quality. PSI,live,ref,control chart,alert: objects drift: shift Sample live traffic, compute drift, trigger human audit when sustained. PSI above .2 on a cohort warrants investigation. O(bins) per metric sampling cheap. print(sum((.6-.5)*math.log(.6/.5)))
```

Edge cases to test: empty inputs, zero denominators, terminal states, identical values, and a large random seed sweep. Compare against a closed-form or brute-force result on a tiny example.

## E. Experimental understanding

**Experiment design.** Monitor PSI and reviewed quality together over four simulated weeks.

Use at least five seeds, record a configuration manifest (data version, seed, code commit), report an effect size with a confidence interval, and include a baseline. Analyse failures individually before trusting the aggregate.

## F. Research perspective

**Foundational sources.** Sculley et al. 2015.

**Open questions.** How distinguish drift from seasonal change?

Distinguish established facts from empirical findings and interpretations. A result that holds in a tabular setting may fail with function approximation; always state the setting.

## G. Mastery assessment

1. **Conceptual.** Explain this idea to a curious beginner using your own analogy. Include the problem that existed before the idea and one real AI system that uses it.
2. **Mathematical.** Using the symbols listed above, reproduce the derivation step by step. State every assumption and identify one step that would fail if an assumption were violated.
3. **Computational and experimental.** Run or adapt the code above on the worked example. Design a controlled experiment with an independent variable, a dependent metric, a baseline and at least five seeds. Explain what result would falsify your expectation.

**Mastery criteria:** all three answers must contain substantive reasoning (40+ characters each), the code must run, and the experiment must be stored with its seed and configuration. Reading this page alone earns no mastery.
