## Concept

An episode is a complete interaction from initial state to terminal state. A trajectory is the ordered record of states, actions and rewards within or across episodes.

## Mathematics

tau = (s_0,a_0,r_1,s_1,...,s_T). T may be random. Episodic tasks have terminal states; continuing tasks do not and require discounting or average-reward objectives.

## Real-world engineering application

Log full trajectories with seeds and environment versions. Use them to compute returns, diagnose failures and replay a specific decision.

## Implementation notes

```python
trajectory.append((state, action, reward, next_state, done))
```

## Failure analysis and debugging

Truncating episodes without marking truncation, which biases value estimates. Dropping the final reward. Treating a truncated episode as terminal.

## References and further reading

Sutton & Barto Ch.3.

## Experiment

Open the interactive visualisation attached to this lesson (type: `trajectory`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
