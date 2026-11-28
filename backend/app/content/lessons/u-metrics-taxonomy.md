# LLM metric taxonomy

## A. Intuition and first principles

LLM metrics answer different questions: likelihood, overlap, semantic similarity, judge preference or task success. Choosing the wrong one invalidates conclusions. Metrics classify as reference-based, reference-free, lexical, embedding, human or judge-based.

Before this idea, practitioners had to rely on ad-hoc rules that worked only on familiar cases. This concept gives a portable way to reason about new situations. Without it, later algorithms would have no common language. In real AI systems it appears whenever a model must choose, estimate or evaluate under uncertainty.

**Simplest possible example:** 

## B. Mathematical foundations

**Formal definition.** 

**Symbols.** 

**Step-by-step derivation**

1. State the definition.
2. Substitute the assumptions.
3. Simplify and interpret.

**Assumptions and boundary conditions.** Every equation here assumes the objects it mentions are well-defined (for example, probabilities sum to one and matrices have compatible shapes). Check these assumptions before applying the result; most implementation bugs are violated assumptions, not algebra errors.

**Common mathematical mistakes.** Using BLEU for chat quality; treating embedding similarity as truth.

## C. Computational understanding



Numerical stability matters: prefer log-space products, centred values and bounded ratios where possible. Store intermediate results so a single pass can be replayed.

## D. Implementation

```python
LLM metrics answer different questions: likelihood, overlap, semantic similarity, judge preference or task success. Choosing the wrong one invalidates conclusions. Metrics classify as reference-based, reference-free, lexical, embedding, human or judge-based. lexical,semantic,judge,task success: metric families validity: fit to construct Map construct to metric family, validate against human labels. BLEU measures n-gram overlap, not factuality exact match fails on valid paraphrases. Lexical metrics O(n) embedding metrics require model inference. print('BLEU != factuality')
```

Edge cases to test: empty inputs, zero denominators, terminal states, identical values, and a large random seed sweep. Compare against a closed-form or brute-force result on a tiny example.

## E. Experimental understanding

**Experiment design.** Correlate each metric family with human judgments on a small set.

Use at least five seeds, record a configuration manifest (data version, seed, code commit), report an effect size with a confidence interval, and include a baseline. Analyse failures individually before trusting the aggregate.

## F. Research perspective

**Foundational sources.** Reiter 2018 BLEU; Zhang et al. BERTScore.

**Open questions.** Which metrics predict downstream utility?

Distinguish established facts from empirical findings and interpretations. A result that holds in a tabular setting may fail with function approximation; always state the setting.

## G. Mastery assessment

1. **Conceptual.** Explain this idea to a curious beginner using your own analogy. Include the problem that existed before the idea and one real AI system that uses it.
2. **Mathematical.** Using the symbols listed above, reproduce the derivation step by step. State every assumption and identify one step that would fail if an assumption were violated.
3. **Computational and experimental.** Run or adapt the code above on the worked example. Design a controlled experiment with an independent variable, a dependent metric, a baseline and at least five seeds. Explain what result would falsify your expectation.

**Mastery criteria:** all three answers must contain substantive reasoning (40+ characters each), the code must run, and the experiment must be stored with its seed and configuration. Reading this page alone earns no mastery.
