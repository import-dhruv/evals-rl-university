## Concept

Robustness measures how stable benchmark rankings are to perturbations in prompts, seeds, scorers and item sampling. A robust benchmark supports conclusions that survive these changes.

## Mathematics

Compute rank correlation between the original leaderboard and perturbed versions. If Spearman rho drops sharply under paraphrasing, the ranking is brittle. Bootstrap over items to estimate rank stability.

## Real-world engineering application

Run perturbation suites (paraphrase, order, few-shot examples), publish all results, and treat instability as a benchmark defect rather than model variance.

## Implementation notes

```python
rho = spearman_rank(rank_original, rank_paraphrased)
```

## Failure analysis and debugging

Reporting only the canonical prompt result. Ignoring seed variance. Removing items post hoc because they changed the ranking.

## References and further reading

HELM arXiv:2211.09110; benchmark robustness studies.

## Experiment

Open the interactive visualisation attached to this lesson (type: `dashboard`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
