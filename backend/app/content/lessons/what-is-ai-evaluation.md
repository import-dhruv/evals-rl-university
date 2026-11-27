## Concept

Traditional software testing asks a binary question: for a known input, does the program return the exact expected output? AI systems break that contract. The same prompt can produce different answers, there is no finite enumeration of inputs, and "correct" is often a matter of degree or human preference. **AI evaluation** is the discipline of measuring the quality, reliability, and safety behaviour of a system whose outputs are probabilistic and whose specification is incomplete.

Three distinctions matter immediately:

1. **Deterministic vs probabilistic tests.** A unit test asserts `f(x) == y`. An AI eval asserts `E[quality(f(x))] >= threshold` over a distribution of prompts, often with a confidence interval. One passing run is evidence about a sample, not about the system.
2. **Offline vs online evaluation.** Offline evals run on a fixed dataset before deployment: cheap, reproducible, but susceptible to distribution shift and contamination. Online evals measure live traffic: realistic, but confounded by user behaviour and slow to collect.
3. **Human vs automated evaluation.** Humans are the gold standard for subjective qualities but are expensive, slow, and noisy. Automated metrics and LLM judges scale, but inherit their own biases and must be calibrated against human labels.

## Mathematics

Let a model be a stochastic policy $\pi_\theta(y \mid x)$ and a dataset be pairs $(x_i, y_i^\*) \sim \mathcal{D}$. An evaluation metric is an estimator

$$
\hat{M} = \frac{1}{n}\sum_{i=1}^{n} m(y_i, y_i^\*), \qquad y_i \sim \pi_\theta(\cdot \mid x_i).
$$

Because $y_i$ is sampled, $\hat{M}$ is a random variable. Its standard error is approximately $\sqrt{\operatorname{Var}(m)/n}$, so doubling precision costs four times the samples. This is why a 1-point improvement on 50 examples is usually noise.

A useful mental model: **evaluation is measurement**, with all the usual requirements of validity (are you measuring the thing you claim?) and reliability (would you get the same number twice?).

## Interactive visual

The pipeline figure in this lesson shows the four stages: dataset → system under test → metric → decision. Open the benchmark lab later to see each stage produce real numbers.

## Engineering application

Before shipping a change to a prompt, model, or retrieval index, you need a regression gate: a fixed dataset, a fixed seed, a metric with an uncertainty estimate, and a rule that blocks the merge if quality drops. This is the same role as a unit-test suite, but with statistical thresholds instead of equality assertions.

## Code

```python
# A minimal evaluation loop — every component is replaceable.
def evaluate(model, dataset, metric):
    records = []
    for case in dataset:
        prediction = model(case["input"])
        records.append(metric(prediction, case["expected"]))
    return sum(records) / len(records)
```

## Experiment

In the accompanying exercise you will implement the core of an evaluation framework from scratch: a metric that scores predictions and a runner that aggregates scores. You then run the `qa10` dataset through the evaluation API and inspect exact match.

## Failure modes

- **Contamination:** the evaluation set leaked into training. The score measures memorisation.
- **Saturation:** every model scores ~99%, so the benchmark no longer discriminates.
- **Proxy mismatch:** optimising exact match while users care about factuality and tone.
- **Non-reproducibility:** no seed, no dataset version, no model version — the result cannot be recovered.

## References

- Sutton & Barto, *Reinforcement Learning: An Introduction* (2nd ed.) — on estimation and experimental method.
- HELM: Holistic Evaluation of Language Models, arXiv:2211.09110.
- The documented datasets and metric implementations in this repository (`backend/app/labs/`).
