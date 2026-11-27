## Concept

Human labels are noisy. Measuring agreement quantifies how much of the apparent signal is shared understanding versus annotator idiosyncrasy. It sets the realistic ceiling for automated judges.

## Mathematics

Cohen's kappa corrects for chance for two raters; Krippendorff's alpha generalises to many raters and missing labels. Both equal 1 for perfect agreement and 0 for chance-level agreement.

## Real-world engineering application

Run a pilot annotation round, compute agreement, revise ambiguous examples, and re-measure. Report per-category agreement to find which rubric items need clarification.

## Implementation notes

```python
kappa = (po - pe)/(1 - pe)  # two annotators, binary labels
```

## Failure analysis and debugging

Using raw percent agreement on imbalanced labels, ignoring low agreement on a critical category, and averaging away disagreements instead of investigating them.

## References and further reading

Krippendorff (2018); the Cohen's kappa exercise in this platform.

## Experiment

Open the interactive visualisation attached to this lesson (type: `judge_bias`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
