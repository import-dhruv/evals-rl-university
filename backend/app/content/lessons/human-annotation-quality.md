## Concept

Annotation quality is governed by guidelines, rater training, task design and monitoring. Poor labels cap the performance of any model trained on them.

## Mathematics

Estimate label noise with repeat annotations on the same items. Report disagreement as data, not as an error to delete. Use gold-standard items to detect inattentive raters.

## Real-world engineering application

Run calibration sessions, provide examples for edge cases, and audit a random sample weekly. Track per-rater agreement and give feedback.

## Implementation notes

```python
agreement = mean(label_i == label_j for repeated items)
```

## Failure analysis and debugging

Removing all disagreed items, which biases data toward easy cases. Assuming expert raters need no guidelines. Ignoring fatigue effects over long sessions.

## References and further reading

Krippendorff, *Content Analysis* (2018).

## Experiment

Open the interactive visualisation attached to this lesson (type: `judge_bias`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
