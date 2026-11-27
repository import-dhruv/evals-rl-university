## Concept

A metric converts a list of predictions and references into a number you can act on. Classification metrics come from the confusion matrix; generation metrics compare strings or semantic content. Implementing them yourself once is the fastest way to understand what a library metric is actually doing — and what it hides.

For binary classification with positive label $P$:

- $\text{TP}$: predicted $P$, actually $P$
- $\text{FP}$: predicted $P$, actually $N$
- $\text{FN}$: predicted $N$, actually $P$

$$
\text{precision} = \frac{TP}{TP + FP}, \quad
\text{recall} = \frac{TP}{TP + FN}, \quad
F_1 = \frac{2PR}{P + R}.
$$

Exact match (EM) is the workhorse of short-answer evaluation:

$$
EM = \frac{1}{n}\sum_i \mathbb{1}[\operatorname{normalise}(\hat{y}_i) = \operatorname{normalise}(y_i^*)].
$$

Normalisation (lowercasing, whitespace collapsing, punctuation stripping) is a policy decision, not a neutral implementation detail. Always record it with the result.

## Mathematics

$F_1$ is the harmonic mean of precision and recall, which penalises imbalance more harshly than the arithmetic mean. The general $F_\beta$ weights recall $\beta$ times as much as precision:

$$
F_\beta = (1+\beta^2)\frac{PR}{\beta^2 P + R}.
$$

Macro-averaging computes per-label scores then averages them (each label counts equally); micro/weighted averaging pools counts (each example counts equally). Choose based on whether rare labels matter to you.

## Interactive visual

The confusion-matrix view shows rows as true labels and columns as predictions. Off-diagonal mass tells you *which* mistakes the model makes — something a single accuracy number hides. Generate one with `POST /api/evals/evaluate` using `metric=report`.

## Engineering application

A spam classifier with 99% accuracy can be useless if only 1% of messages are spam: always predicting "not spam" achieves it. Precision matters for user-facing false positives; recall matters for missed safety violations. The metric must follow the cost of errors in your domain.

## Code

```python
def precision_recall_f1(predicted, reference, positive):
    tp = sum(p == positive and r == positive for p, r in zip(predicted, reference))
    fp = sum(p == positive and r != positive for p, r in zip(predicted, reference))
    fn = sum(p != positive and r == positive for p, r in zip(predicted, reference))
    precision = tp / (tp + fp) if tp + fp else 0.0
    recall = tp / (tp + fn) if tp + fn else 0.0
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
    return precision, recall, f1
```

## Experiment

Implement `precision_recall_f1` in the coding exercise. Hidden tests cover the zero-division case (no predictions of the positive class), perfect scores, and imbalanced labels. Then evaluate the `sentiment20` dataset through the API.

## Failure modes

- Division by zero when a class is absent — return 0, not `NaN`.
- Comparing strings before normalisation (e.g. `"Paris."` vs `"paris"`).
- Reporting accuracy on a highly imbalanced dataset.
- Treating a macro average as if it were per-example accuracy.

## References

- Powers, D. M. W., *Evaluation: From Precision, Recall and F-Measure to ROC, Informedness, Markedness & Correlation* (2011).
- scikit-learn documentation on metrics (for comparison after implementing from scratch).
