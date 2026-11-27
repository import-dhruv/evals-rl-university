## Concept

Prioritised replay samples transitions with high TD error more often, focusing learning on surprising experiences. It improves sample efficiency but biases the data distribution.

## Mathematics

Priority p_i = |delta_i| + eps; sampling probability P(i)=p_i^alpha / sum_j p_j^alpha. Importance weights w_i=(1/(N P(i)))^beta correct the bias. Anneal beta to 1.

## Real-world engineering application

Store priorities in a sum-tree for O(log N) sampling. Monitor the distribution of sampled priorities; if it collapses to uniform, alpha is too small.

## Implementation notes

```python
w = (1/(N*P_i))**beta; loss = (w * td_error**2).mean()
```

## Failure analysis and debugging

Forgetting importance weights, which biases the loss. Setting beta=0 permanently. Letting a few high-error transitions dominate forever.

## References and further reading

Schaul et al., arXiv:1511.05952.

## Experiment

Open the interactive visualisation attached to this lesson (type: `q_heatmap`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
