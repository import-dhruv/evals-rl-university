# LLM judge architecture and task design

## A. Intuition and first principles

A judge is a measurement instrument built from a model, prompt, rubric and aggregation rule. Before it, human grading was the only option for open answers but did not scale. It converts subjective quality into comparable scores. Judge J(x,y,rubric) returns score or preference. System comprises prompt template, answer order policy, scoring rule and calibration set.

Before this idea, practitioners had to rely on ad-hoc rules that worked only on familiar cases. This concept gives a portable way to reason about new situations. Without it, later algorithms would have no common language. In real AI systems it appears whenever a model must choose, estimate or evaluate under uncertainty.

**Simplest possible example:** Judge J(x,y,rubric) returns score or preference. System comprises prompt template, answer order policy, scoring rule and calibration set.

## B. Mathematical foundations

**Formal definition.** 

**Symbols.** 

**Step-by-step derivation**

1. State the definition.
2. Substitute the assumptions.
3. Simplify and interpret.

**Assumptions and boundary conditions.** Every equation here assumes the objects it mentions are well-defined (for example, probabilities sum to one and matrices have compatible shapes). Check these assumptions before applying the result; most implementation bugs are violated assumptions, not algebra errors.

**Common mathematical mistakes.** Uncalibrated judge treated as truth; identity leakage.

## C. Computational understanding



Numerical stability matters: prefer log-space products, centred values and bounded ratios where possible. Store intermediate results so a single pass can be replayed.

## D. Implementation

```python
Judge J(x,y,rubric) returns score or preference. System comprises prompt template, answer order policy, scoring rule and calibration set. J,x,y,rubric,score,calibration: components instrument: framing Define rubric, blind model identity, randomise order, calibrate on human labels, freeze version. Two answers A and B judged in both orders with anchors correctness 0-2 and evidence 0-2. Inference O(judged pairs) calibration O(human labels). def judge(pair,rubric): return rubric_score(pair,rubric)\
print(judge(('A','B'),'correctness'))
```

Edge cases to test: empty inputs, zero denominators, terminal states, identical values, and a large random seed sweep. Compare against a closed-form or brute-force result on a tiny example.

## E. Experimental understanding

**Experiment design.** Hypothesis: calibrated judge agrees with humans. Vary rubric and order, measure kappa and ECE.

Use at least five seeds, record a configuration manifest (data version, seed, code commit), report an effect size with a confidence interval, and include a baseline. Analyse failures individually before trusting the aggregate.

## F. Research perspective

**Foundational sources.** Zheng et al. arXiv:2306.05685; Bavaresco et al. 2024.

**Open questions.** Can judges be calibrated across domains without new human labels?

Distinguish established facts from empirical findings and interpretations. A result that holds in a tabular setting may fail with function approximation; always state the setting.

## G. Mastery assessment

1. **Conceptual.** Explain this idea to a curious beginner using your own analogy. Include the problem that existed before the idea and one real AI system that uses it.
2. **Mathematical.** Using the symbols listed above, reproduce the derivation step by step. State every assumption and identify one step that would fail if an assumption were violated.
3. **Computational and experimental.** Run or adapt the code above on the worked example. Design a controlled experiment with an independent variable, a dependent metric, a baseline and at least five seeds. Explain what result would falsify your expectation.

**Mastery criteria:** all three answers must contain substantive reasoning (40+ characters each), the code must run, and the experiment must be stored with its seed and configuration. Reading this page alone earns no mastery.
