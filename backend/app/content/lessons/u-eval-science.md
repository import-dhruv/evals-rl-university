# What evaluation really measures

## A. Intuition and first principles

Evaluation is measurement of an imperfect system against a stated purpose. Before it, teams argued from anecdotes and demos. It converts a vague claim into a number with uncertainty. In AI it gates releases, compares models and detects regressions.

Before this idea, practitioners had to rely on ad-hoc rules that worked only on familiar cases. This concept gives a portable way to reason about new situations. Without it, later algorithms would have no common language. In real AI systems it appears whenever a model must choose, estimate or evaluate under uncertainty.

**Simplest possible example:** Evaluation estimates a quality functional Q(pi,D) over model pi and task distribution D using a finite sample. The estimate is noisy because both cases and model outputs vary.

## B. Mathematical foundations

**Formal definition.** Evaluation estimates a quality functional Q(pi,D) over model pi and task distribution D using a finite sample. The estimate is noisy because both cases and model outputs vary.

**Symbols.** 

**Step-by-step derivation**

1. State the definition.
2. Substitute the assumptions.
3. Simplify and interpret.

**Assumptions and boundary conditions.** Every equation here assumes the objects it mentions are well-defined (for example, probabilities sum to one and matrices have compatible shapes). Check these assumptions before applying the result; most implementation bugs are violated assumptions, not algebra errors.

**Common mathematical mistakes.** Treating one demo as evidence; claiming more than the interval supports.

## C. Computational understanding



Numerical stability matters: prefer log-space products, centred values and bounded ratios where possible. Store intermediate results so a single pass can be replayed.

## D. Implementation

```python
Evaluation is measurement of an imperfect system against a stated purpose. Before it, teams argued from anecdotes and demos. It converts a vague claim into a number with uncertainty. In AI it gates releases, compares models and detects regressions. Evaluation estimates a quality functional Q(pi,D) over model pi and task distribution D using a finite sample. The estimate is noisy because both cases and model outputs vary. pi: policy/model D: task distribution Q: quality functional estimate: sampled value Define construct, sample cases, score outputs, attach uncertainty, compare with baseline. A 100-case QA set with 82 correct gives a point estimate 0.82 and a bootstrap interval around 0.74-0.89. Sample cost O(n) model calls storing per-case results O(n) records. def score(preds,refs): return sum(p==r for p,r in zip(preds,refs))/len(refs)\
print(score(['a','b'],['a','a']))
```

Edge cases to test: empty inputs, zero denominators, terminal states, identical values, and a large random seed sweep. Compare against a closed-form or brute-force result on a tiny example.

## E. Experimental understanding

**Experiment design.** Hypothesis: model A exceeds B. Vary case sample, measure paired difference, baseline random scoring.

Use at least five seeds, record a configuration manifest (data version, seed, code commit), report an effect size with a confidence interval, and include a baseline. Analyse failures individually before trusting the aggregate.

## F. Research perspective

**Foundational sources.** Sculley et al. Hidden Technical Debt 2015; HELM arXiv:2211.09110.

**Open questions.** Can evaluation measure general capability or only task-specific behaviour?

Distinguish established facts from empirical findings and interpretations. A result that holds in a tabular setting may fail with function approximation; always state the setting.

## G. Mastery assessment

1. **Conceptual.** Explain this idea to a curious beginner using your own analogy. Include the problem that existed before the idea and one real AI system that uses it.
2. **Mathematical.** Using the symbols listed above, reproduce the derivation step by step. State every assumption and identify one step that would fail if an assumption were violated.
3. **Computational and experimental.** Run or adapt the code above on the worked example. Design a controlled experiment with an independent variable, a dependent metric, a baseline and at least five seeds. Explain what result would falsify your expectation.

**Mastery criteria:** all three answers must contain substantive reasoning (40+ characters each), the code must run, and the experiment must be stored with its seed and configuration. Reading this page alone earns no mastery.
