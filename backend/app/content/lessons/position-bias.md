## Concept

Position bias is the tendency of a pairwise judge to prefer the first (or second) response regardless of content. It is one of the most reproducible biases in LLM judging.

## Mathematics

Estimate position bias as P(A wins | A shown first) - P(A wins | A shown second) on the same pairs. A bias-free judge yields zero difference. Include the bias term gamma_pos in a Bradley-Terry model.

## Real-world engineering application

Run every pair in both orders and average the decisions, or randomise order in the production judge. Report the swap-consistency rate as a monitoring metric.

## Implementation notes

```python
win_first = mean(judge(a,b) for pairs); win_second = mean(judge(b,a) for pairs)
```

## Failure analysis and debugging

Judging each pair once, using a fixed A/B assignment correlated with model identity, and ignoring the bias when comparing close models.

## References and further reading

Zheng et al., arXiv:2306.05685; the bias simulator lab in this platform.

## Experiment

Open the interactive visualisation attached to this lesson (type: `judge_bias`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
