## Concept

Reference-free evaluation scores a response using only the prompt and a rubric, without a gold answer. It scales to open-ended tasks where writing references is expensive, but it is more subjective and judge-dependent.

## Mathematics

A rubric judge computes s = J(x, y, rubric) in [0,1]. Because J is itself a model, the measurement includes judge bias; calibrate on a human-labelled subset and report agreement.

## Real-world engineering application

Define rubrics with observable criteria ('states the correct error code') rather than global adjectives ('is helpful'). Run two judge models and flag disagreements for human review.

## Implementation notes

```python
score = judge(prompt, response, rubric="correctness: 0-2; evidence: 0-2")
```

## Failure analysis and debugging

Rubric vagueness, judge self-preference, and score compression around the middle of the scale. Without a reference, a fluent but factually empty answer can score highly.

## References and further reading

Zheng et al., arXiv:2306.05685; RAGAS arXiv:2309.15217.

## Experiment

Open the interactive visualisation attached to this lesson (type: `judge_bias`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
