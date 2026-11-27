## Concept

State is what the agent knows, action is what it can do, and reward is the scalar feedback that defines the objective. Reward design determines what the agent will actually learn.

## Mathematics

Rewards are functions R(s,a,s'). Dense rewards ease learning but can distort behaviour; sparse rewards are faithful but hard to learn from. The discount factor determines how far reward propagates.

## Real-world engineering application

Start with the simplest reward that expresses the goal, test with a scripted policy, and inspect trajectories for loopholes before training.

## Implementation notes

```python
reward = 1.0 if reached_goal else -0.04  # small step cost
```

## Failure analysis and debugging

Reward hacking through an unintended shortcut. Sparse reward with no shaping leading to no learning signal. Scaling rewards differently across environments without normalising advantages.

## References and further reading

Sutton & Barto Ch.3; Amodei et al. arXiv:1606.06565.

## Experiment

Open the interactive visualisation attached to this lesson (type: `trajectory`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
