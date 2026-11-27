## Concept

Judge reliability combines agreement with humans, internal consistency and invariance to irrelevant perturbations. A reliable judge gives stable decisions under harmless changes.

## Mathematics

Test-retest reliability: judge the same pairs twice with different seeds. Invariance: swap order, change length formatting, or paraphrase, and measure decision flip rate. Report Krippendorff's alpha for multiple judges.

## Real-world engineering application

Track these metrics on a fixed audit set as a regression suite. A judge upgrade that lowers agreement or increases flip rate should block deployment.

## Implementation notes

```python
alpha = krippendorff_alpha(judge_labels, human_labels)
```

## Failure analysis and debugging

Treating a single judge model as a permanent standard, using temperature 0 without checking variance, and changing the prompt without re-running the audit.

## References and further reading

Zheng et al., arXiv:2306.05685; Krippendorff, *Content Analysis* (2018).

## Experiment

Open the interactive visualisation attached to this lesson (type: `judge_bias`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
