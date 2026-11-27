## Concept

Adversarial cases are deliberately constructed to break superficial heuristics. They test whether a system understands the task rather than matching patterns.

## Mathematics

Generate perturbations that preserve the correct answer but change surface features: paraphrases, typos, irrelevant context, formatting changes. Measure robustness gap = clean score - adversarial score.

## Real-world engineering application

Include human validation so perturbations do not change ground truth. Report clean and adversarial scores side by side, plus the worst subgroup.

## Implementation notes

```python
gap = accuracy(clean) - accuracy(adversarial)
```

## Failure analysis and debugging

Adversarial examples that actually change the answer. Only testing one perturbation type. Treating a large robustness gap as acceptable without analysis.

## References and further reading

HELM arXiv:2211.09110; adversarial NLP literature.

## Experiment

Open the interactive visualisation attached to this lesson (type: `per_case_table`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
