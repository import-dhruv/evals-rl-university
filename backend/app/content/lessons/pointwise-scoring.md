## Concept

Pointwise scoring assigns an absolute score to one response, often on a 1-5 or 1-10 scale. It is simple and gives a per-response label, but scales are subjective and differ across judge models.

## Mathematics

Map raw ratings to a calibrated score by fitting an isotonic regression against human ratings. Report the distribution of scores, not only the mean; compression near the middle indicates an uninformative rubric.

## Real-world engineering application

Use anchored rubrics with concrete descriptions for each score level. Include a few calibration examples in the judge prompt. Track score drift when the judge model version changes.

## Implementation notes

```python
score = judge(prompt, response, anchors={1:"wrong", 5:"fully correct"})
```

## Failure analysis and debugging

Score compression, scale misuse, and comparing scores from different judge models without calibration. Assuming a 4/5 from one judge equals a 4/5 from another.

## References and further reading

Zheng et al., arXiv:2306.05685.

## Experiment

Open the interactive visualisation attached to this lesson (type: `judge_bias`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
