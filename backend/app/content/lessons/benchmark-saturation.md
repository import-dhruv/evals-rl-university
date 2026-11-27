## Concept

A benchmark is saturated when most systems score near the ceiling, leaving little room to discriminate capability. Saturation is a sign to retire or extend the benchmark, not to celebrate.

## Mathematics

Track score distributions over time. When the gap between the top models is smaller than the confidence interval, the benchmark no longer supports ranking. Item response theory can identify which items still carry information.

## Real-world engineering application

Add harder items, introduce adversarial variants, or move to a dynamic benchmark with held-out refresh. Publish the old version's checksum so historical results stay interpretable.

## Implementation notes

```python
if top - second < ci_width: declare_saturated()
```

## Failure analysis and debugging

Continuing to report a saturated metric as evidence of progress, quietly replacing items without versioning, and interpreting small differences on saturated sets as meaningful.

## References and further reading

None — benchmark lifecycle practice. See HELM arXiv:2211.09110.

## Experiment

Open the interactive visualisation attached to this lesson (type: `dashboard`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
