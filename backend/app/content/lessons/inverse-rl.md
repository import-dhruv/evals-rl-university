## Concept

Inverse RL infers a reward function from demonstrated behaviour. It is useful when the task is easy to demonstrate but hard to specify.

## Mathematics

Assume demonstrations are near-optimal under an unknown reward r. Maximum-entropy IRL fits r so demonstrated trajectories have high probability relative to alternatives. The reward is ambiguous up to a constant and potential-based shaping.

## Real-world engineering application

Evaluate the learned reward by training a new policy and comparing behaviour, not by reward magnitude. Use held-out demonstrations to test generalisation.

## Implementation notes

```python
likelihood = exp(reward(trajectory)/Z)
```

## Failure analysis and debugging

Believing the recovered reward is unique. Evaluating on the same demonstrations used for inference. Ignoring demonstrator suboptimality.

## References and further reading

Ng & Harada (2000); Ziebart et al. MaxEnt IRL (2008).

## Experiment

Open the interactive visualisation attached to this lesson (type: `none`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
