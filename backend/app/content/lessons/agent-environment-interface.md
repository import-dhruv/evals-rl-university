## Concept

RL is framed as an agent that observes a state, chooses an action and receives a reward and next state from an environment. The interface defines what the agent can know and control.

## Mathematics

At step t: (s_t, a_t, r_{t+1}, s_{t+1}) ~ P(.|s_t,a_t). The observation o_t may differ from the true state s_t in partially observable settings. The agent's policy maps history or observation to an action distribution.

## Real-world engineering application

Implement reset() and step() with typed spaces and validate action shapes. Keep environment randomness seeded separately from agent randomness so each can be reproduced.

## Implementation notes

```python
obs, info = env.reset(seed=0); obs, r, done, info = env.step(action)
```

## Failure analysis and debugging

Confusing observation with state. Leaking privileged state into the agent. Non-deterministic resets that make two runs incomparable.

## References and further reading

Sutton & Barto Ch.3.

## Experiment

Open the interactive visualisation attached to this lesson (type: `none`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
