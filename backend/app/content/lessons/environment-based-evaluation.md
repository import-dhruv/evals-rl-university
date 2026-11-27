## Concept

Environment-based evaluation runs an agent inside a simulated or replica world with explicit state and rules. It differs from static QA because actions change the environment and observations depend on history.

## Mathematics

An environment is a tuple (S, A, T, O, R, G). Evaluation samples episodes and scores the goal predicate. Reproducibility requires frozen initial states and deterministic transitions given a seed.

## Real-world engineering application

Validate the environment with a scripted oracle before evaluating agents. Version fixture data, log every state transition, and check that goal predicates cannot be satisfied outside intended paths.

## Implementation notes

```python
state = env.reset(seed=0); done = goal(state)
```

## Failure analysis and debugging

Unseeded environments making results incomparable. Environment bugs misattributed to the agent. Reward functions that permit shortcuts.

## References and further reading

WebArena arXiv:2307.13854; AgentBench arXiv:2308.03688.

## Experiment

Open the interactive visualisation attached to this lesson (type: `trajectory`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
