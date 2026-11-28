# K-armed bandit formalisation

## A. Intuition and first principles

A k-armed bandit is the simplest decision problem: choose one of k actions, receive one reward, no state transitions. It isolates exploration.

Before this idea, practitioners had to rely on ad-hoc rules that worked only on familiar cases. This concept gives a portable way to reason about new situations. Without it, later algorithms would have no common language. In real AI systems it appears whenever a model must choose, estimate or evaluate under uncertainty.

**Simplest possible example:** Three arms with means .1,.4,1.5: best is arm 3. Sampling O(t) exact expectation O(k).

## B. Mathematical foundations

**Formal definition.** Action value q(a)=E[R|a]. Optimal action a*=argmax q(a). Regret R_t=t q(a*)-E[sum r_i].

**Symbols.** k,q(a),a*,R_t: objects one-step: assumption

**Step-by-step derivation**

1. Sample each arm, estimate q, compute regret against oracle.

**Assumptions and boundary conditions.** Every equation here assumes the objects it mentions are well-defined (for example, probabilities sum to one and matrices have compatible shapes). Check these assumptions before applying the result; most implementation bugs are violated assumptions, not algebra errors.

**Common mathematical mistakes.** Assuming estimates are true values; ignoring noise.

## C. Computational understanding

means=[.1,.4,1.5]

Numerical stability matters: prefer log-space products, centred values and bounded ratios where possible. Store intermediate results so a single pass can be replayed.

## D. Implementation

```python
print(max(range(3),key=lambda i:means[i]))
```

Edge cases to test: empty inputs, zero denominators, terminal states, identical values, and a large random seed sweep. Compare against a closed-form or brute-force result on a tiny example.

## E. Experimental understanding

**Experiment design.** Compare empirical regret to oracle across 1000 steps and five seeds.

Use at least five seeds, record a configuration manifest (data version, seed, code commit), report an effect size with a confidence interval, and include a baseline. Analyse failures individually before trusting the aggregate.

## F. Research perspective

**Foundational sources.** Sutton and Barto Ch2; Lattimore and Szepesvari.

**Open questions.** How do bandit insights transfer to stateful RL?

Distinguish established facts from empirical findings and interpretations. A result that holds in a tabular setting may fail with function approximation; always state the setting.

## G. Mastery assessment

1. **Conceptual.** Explain this idea to a curious beginner using your own analogy. Include the problem that existed before the idea and one real AI system that uses it.
2. **Mathematical.** Using the symbols listed above, reproduce the derivation step by step. State every assumption and identify one step that would fail if an assumption were violated.
3. **Computational and experimental.** Run or adapt the code above on the worked example. Design a controlled experiment with an independent variable, a dependent metric, a baseline and at least five seeds. Explain what result would falsify your expectation.

**Mastery criteria:** all three answers must contain substantive reasoning (40+ characters each), the code must run, and the experiment must be stored with its seed and configuration. Reading this page alone earns no mastery.
