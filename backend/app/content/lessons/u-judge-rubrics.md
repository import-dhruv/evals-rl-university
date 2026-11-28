# Rubric design and anchoring

## A. Intuition and first principles

A rubric decomposes vague quality into observable criteria with anchors. It is the instrument's scale a bad rubric produces precise but meaningless numbers. Criteria c_1..c_k with anchors a_ij and weights w_i. Score=sum w_i c_i, weights sum to one. c_i,a_ij,w_i,score: rubric objects observable: requirement Draft criteria from failure analysis, write anchors, pilot on 30 cases, revise. Correctness anchor 0 wrong, 1 partial, 2 exact

Before this idea, practitioners had to rely on ad-hoc rules that worked only on familiar cases. This concept gives a portable way to reason about new situations. Without it, later algorithms would have no common language. In real AI systems it appears whenever a model must choose, estimate or evaluate under uncertainty.

**Simplest possible example:** Pilot O(30*judge calls) applying rubric O(k) per case.

## B. Mathematical foundations

**Formal definition.** 

**Symbols.** 

**Step-by-step derivation**

1. Evidence anchor 0 none, 1 vague, 2 cited.

**Assumptions and boundary conditions.** Every equation here assumes the objects it mentions are well-defined (for example, probabilities sum to one and matrices have compatible shapes). Check these assumptions before applying the result; most implementation bugs are violated assumptions, not algebra errors.

**Common mathematical mistakes.** Overlapping criteria; weights chosen after seeing results.

## C. Computational understanding

rubric={'correctness':.6,'evidence':.4}

Numerical stability matters: prefer log-space products, centred values and bounded ratios where possible. Store intermediate results so a single pass can be replayed.

## D. Implementation

```python
print(sum(rubric.values()))
```

Edge cases to test: empty inputs, zero denominators, terminal states, identical values, and a large random seed sweep. Compare against a closed-form or brute-force result on a tiny example.

## E. Experimental understanding

**Experiment design.** Compare rubric versions on the same human-labelled set and measure agreement gain.

Use at least five seeds, record a configuration manifest (data version, seed, code commit), report an effect size with a confidence interval, and include a baseline. Analyse failures individually before trusting the aggregate.

## F. Research perspective

**Foundational sources.** Zheng et al. arXiv:2306.05685.

**Open questions.** How avoid rubrics that reward style over substance?

Distinguish established facts from empirical findings and interpretations. A result that holds in a tabular setting may fail with function approximation; always state the setting.

## G. Mastery assessment

1. **Conceptual.** Explain this idea to a curious beginner using your own analogy. Include the problem that existed before the idea and one real AI system that uses it.
2. **Mathematical.** Using the symbols listed above, reproduce the derivation step by step. State every assumption and identify one step that would fail if an assumption were violated.
3. **Computational and experimental.** Run or adapt the code above on the worked example. Design a controlled experiment with an independent variable, a dependent metric, a baseline and at least five seeds. Explain what result would falsify your expectation.

**Mastery criteria:** all three answers must contain substantive reasoning (40+ characters each), the code must run, and the experiment must be stored with its seed and configuration. Reading this page alone earns no mastery.
