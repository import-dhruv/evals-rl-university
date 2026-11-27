## Concept

Model-free RL learns value functions or policies directly from experience without learning environment dynamics. It is simpler and often more robust, but sample-hungry.

## Mathematics

Value-based methods estimate Q and act greedily; policy-gradient methods optimise pi directly; actor-critic combines them. No model is used for planning.

## Real-world engineering application

Use model-free baselines first. When interaction is expensive, compare against model-based or offline methods with equal data budgets.

## Implementation notes

```python
q[s,a] += alpha*(r+gamma*max(q[s2])-q[s,a])
```

## Failure analysis and debugging

Calling any TD method 'model-free' while using a known transition model for targets. Ignoring sample efficiency when interaction is costly. Assuming model-free always beats model-based asymptotically.

## References and further reading

Sutton & Barto.

## Experiment

Open the interactive visualisation attached to this lesson (type: `q_heatmap`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
