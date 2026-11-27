## Concept

Rejection sampling generates multiple candidates, scores them with a reward model or verifier, and keeps the best. It is a simple form of inference-time or training-time improvement.

## Mathematics

Draw y_1..y_N from pi, compute r_i, keep those above a threshold or the argmax. Accepted samples follow a reweighted distribution proportional to exp(r/beta).

## Real-world engineering application

Use as a baseline before implementing RL. Track acceptance rate and score of accepted outputs. Note that it does not update the policy unless you fine-tune on accepted samples.

## Implementation notes

```python
best = max(samples, key=reward)
```

## Failure analysis and debugging

Assuming rejection sampling improves the underlying model. Using the same reward model to select and evaluate. Ignoring the compute cost of N samples.

## References and further reading

Ouyang et al. arXiv:2203.02155; DeepSeek-R1 arXiv:2501.12948.

## Experiment

Open the interactive visualisation attached to this lesson (type: `best_of_n`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
