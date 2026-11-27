## Concept

DQN uses a neural network to approximate action values in discrete-action environments. Experience replay and a target network stabilise training.

## Mathematics

Loss L(theta)=E[(r + gamma max_a' Q(s',a';theta^-) - Q(s,a;theta))^2]. Replay breaks temporal correlation; theta^- is updated slowly.

## Real-world engineering application

Implement replay with uniform sampling, a fixed target-update interval, and epsilon decay. Plot episode reward and Q-value magnitude; rising Q without reward suggests overestimation.

## Implementation notes

```python
target = r + gamma * Q_target(s2).max() * (1 - done)
```

## Failure analysis and debugging

Forgetting to store (s,a,r,s',done) as a tuple. Updating the target too frequently. Using the wrong done handling for terminal states.

## References and further reading

Mnih et al., Nature 518 (2015).

## Experiment

Open the interactive visualisation attached to this lesson (type: `q_heatmap`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
