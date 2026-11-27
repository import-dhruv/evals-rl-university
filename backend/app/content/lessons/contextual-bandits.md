## Concept

Contextual bandits are one-step decision problems where the agent observes a context, chooses an action and receives a reward. They bridge supervised learning and full RL.

## Mathematics

The policy pi(a|x) is trained to maximise E[r|x,a]. Regret is measured against the best context-dependent policy. LinUCB and Thompson sampling are standard algorithms.

## Real-world engineering application

Log contexts, propensities and rewards. Use off-policy evaluation with inverse propensity weights when logging from a different policy.

## Implementation notes

```python
weight = 1/propensity[a]  # for IPS evaluation
```

## Failure analysis and debugging

Ignoring propensity logging, making offline evaluation impossible. Treating context as action. Applying full RL algorithms to a stateless problem.

## References and further reading

Lattimore & Szepesvari, *Bandit Algorithms*; Sutton & Barto Ch.2.

## Experiment

Open the interactive visualisation attached to this lesson (type: `bandit_curves`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
