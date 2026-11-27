## Concept

After SFT you must check both target-task improvement and regression on general capability. A model that masters a template while losing reasoning is not an improvement.

## Mathematics

Evaluate on held-out instruction types, a general benchmark suite, and safety probes. Compare to the base model under identical prompts. Report per-cohort deltas with confidence intervals.

## Real-world engineering application

Run evaluation before any preference optimisation, so later gains are attributable correctly. Keep the same evaluation harness across stages.

## Implementation notes

```python
deltas = {cohort: score_sft[c]-score_base[c] for c in cohorts}
```

## Failure analysis and debugging

Evaluating only on the fine-tuning distribution. Using the training set for claims of improvement. Ignoring capability regressions hidden by an average score.

## References and further reading

Ouyang et al., arXiv:2203.02155; HELM arXiv:2211.09110.

## Experiment

Open the interactive visualisation attached to this lesson (type: `dashboard`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
