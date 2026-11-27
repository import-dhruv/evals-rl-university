## Concept

Long traces allow more computation but create training instability: vanishing credit, memory cost and drift toward repetition. Managing length is part of the objective.

## Mathematics

Use length penalties or budgets, truncate during training with care, and monitor completion rate. Reward shaping that rewards brevity can hurt hard problems; too much length causes cost blow-ups.

## Real-world engineering application

Bucket results by trace length and accuracy. Detect repetitive loops with n-gram statistics. Compare length-controlled training against unconstrained baselines.

## Implementation notes

```python
if repetition_score(trace) > threshold: reward -= penalty
```

## Failure analysis and debugging

Treating length as a quality metric. Truncating before the answer and counting as wrong without distinguishing causes. Ignoring inference cost in deployment.

## References and further reading

DeepSeek-R1 arXiv:2501.12948.

## Experiment

Open the interactive visualisation attached to this lesson (type: `reward_hacking`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
