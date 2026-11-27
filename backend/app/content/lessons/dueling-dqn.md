## Concept

Dueling DQN splits the Q network into a state-value stream and an advantage stream. It learns which states are valuable even when the action choice does not matter.

## Mathematics

Q(s,a)=V(s)+A(s,a)-mean_a A(s,a). Subtracting the mean removes ambiguity between V and A and preserves the Q ordering.

## Real-world engineering application

Use duelling heads when many actions have similar value. Visualise V and A separately to see whether the state value is carrying most of the learning.

## Implementation notes

```python
v = V(s); a = A(s); q = v + (a - a.mean(dim=-1, keepdim=True))
```

## Failure analysis and debugging

Omitting the mean subtraction, making V and A unidentifiable. Assuming it always improves performance; it helps mainly when action choice is less critical.

## References and further reading

Wang et al., arXiv:1511.06581.

## Experiment

Open the interactive visualisation attached to this lesson (type: `q_heatmap`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
