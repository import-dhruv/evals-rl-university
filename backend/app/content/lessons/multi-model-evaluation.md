## Concept

A multi-model evaluation system compares several candidates under identical conditions. Fairness requires the same prompts, decoding settings, judge and seed across all arms.

## Mathematics

Model the comparison as a randomised block design: cases are blocks, models are treatments. Paired tests (McNemar, paired t) remove between-case variance and give more power than unpaired comparisons.

## Real-world engineering application

Use one runner for all models, cache outputs by (model, prompt, config, seed), and publish a comparison table with confidence intervals for every pairwise difference.

## Implementation notes

```python
p = mcnemar(correct_a, correct_b)  # paired comparison
```

## Failure analysis and debugging

Comparing models evaluated with different prompts or judge versions, ranking by point estimates only, and failing to correct for many pairwise comparisons.

## References and further reading

None — experimental design; see Dietterich (1998).

## Experiment

Open the interactive visualisation attached to this lesson (type: `confidence_intervals`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
