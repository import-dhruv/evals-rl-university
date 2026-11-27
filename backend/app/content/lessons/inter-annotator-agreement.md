## Concept

Inter-annotator agreement quantifies how much raters share a common understanding of the task. Low agreement usually indicates an ambiguous guideline, not careless raters.

## Mathematics

Cohen's kappa for two raters, Krippendorff's alpha for many raters and missing labels. For continuous ratings use intraclass correlation. Always report agreement alongside label distributions.

## Real-world engineering application

Compute agreement per category to find the ambiguous parts of the rubric. Revise guidelines and re-annotate a pilot set. Preserve a gold set for consistency across time.

## Implementation notes

```python
alpha = krippendorff_alpha(ratings)  # handles >2 raters and missing values
```

## Failure analysis and debugging

Reporting raw percent agreement on imbalanced labels. Deleting low-agreement items without investigating. Comparing kappa across datasets with different prevalence.

## References and further reading

Krippendorff (2018).

## Experiment

Open the interactive visualisation attached to this lesson (type: `judge_bias`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
