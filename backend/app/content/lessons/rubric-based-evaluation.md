## Concept

A rubric decomposes quality into observable criteria with explicit anchors. It turns a vague judgement into a repeatable measurement instrument. Good rubrics are specific, mutually exclusive where possible, and tied to task requirements.

## Mathematics

A rubric with k criteria produces a vector r in [0,1]^k and a weighted total R = sum w_i r_i. Report both the total and the per-criterion profiles: two models with the same total can fail very differently.

## Real-world engineering application

Draft rubrics from failure analysis, pilot them on 30 cases, revise ambiguous criteria, then freeze the version. Store the rubric hash with every judge result.

## Implementation notes

```python
rubric = {"correctness": 0.6, "evidence": 0.3, "clarity": 0.1}
```

## Failure analysis and debugging

Criteria that overlap or contradict, weights chosen after seeing results, and rubrics that reward verbosity rather than correctness.

## References and further reading

None — measurement design. See MT-Bench methodology (arXiv:2306.05685).

## Experiment

Open the interactive visualisation attached to this lesson (type: `judge_bias`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
