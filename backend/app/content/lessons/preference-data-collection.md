## Concept

Preference data is collected by showing annotators two or more responses and asking which they prefer. The design of that interface determines label quality.

## Mathematics

Show responses in randomised order, allow ties and 'both bad' when appropriate, and record annotator IDs and timestamps. Each comparison yields (x, y_w, y_l, rater).

## Real-world engineering application

Write guidelines with concrete examples, run a pilot round, measure agreement and revise ambiguous criteria. Pay attention to position effects and response length cues.

## Implementation notes

```python
pair = {"prompt": x, "a": y1, "b": y2, "chosen": rater_choice, "order": order}
```

## Failure analysis and debugging

Always showing the chosen response first. Forcing a choice when both answers are bad. Ignoring annotator fatigue and inconsistent labelling.

## References and further reading

Christiano et al., arXiv:1706.03741; Ouyang et al. arXiv:2203.02155.

## Experiment

Open the interactive visualisation attached to this lesson (type: `preference_curve`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
