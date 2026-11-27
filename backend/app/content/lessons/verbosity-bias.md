## Concept

Verbosity bias is the tendency to prefer longer responses even when shorter ones are equally correct or better. It rewards padding and penalises concise expertise.

## Mathematics

Model the effect as a coefficient gamma_len on the length difference: P(A>B) = sigma(s_A - s_B + gamma_len(l_A - l_B)). Estimate gamma_len by regressing judge decisions on length differences while controlling for quality.

## Real-world engineering application

Include length as an explicit rubric criterion only when it matters. Audit by truncating responses to equal token counts and re-judging; large shifts indicate bias. Judges should be told that brevity is not an error.

## Implementation notes

```python
d = judge(long, short); d2 = judge(truncated_long, short)  # compare shifts
```

## Failure analysis and debugging

Scoring length as a proxy for detail, failing to control for question type, and letting a judge reward markdown formatting rather than substance.

## References and further reading

Zheng et al., arXiv:2306.05685.

## Experiment

Open the interactive visualisation attached to this lesson (type: `judge_bias`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
