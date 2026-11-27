## Concept

KTO learns from binary desirable/undesirable labels on individual responses instead of paired comparisons. This makes it applicable when preference pairs are unavailable.

## Mathematics

KTO uses a value function over the implicit reward relative to a reference point; desirable examples are pushed above it and undesirable below. It retains a KL-like regularisation through the reference model.

## Real-world engineering application

Use KTO when your data is outcome-labelled rather than pairwise. Compare against DPO on a converted dataset and audit for length bias.

## Implementation notes

```python
loss = desirable_loss + undesirable_loss  # unary targets
```

## Failure analysis and debugging

Converting pairs to unary labels without preserving information. Assuming KTO removes the need for careful labels. Ignoring the reference point calibration.

## References and further reading

Ethayarajh et al., arXiv:2402.01306.

## Experiment

Open the interactive visualisation attached to this lesson (type: `dpo_shift`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
