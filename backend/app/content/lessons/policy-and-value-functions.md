## Concept

A policy is a mapping from state to action probabilities. A value function estimates expected return from a state or state-action pair under a policy. They are complementary representations of behaviour.

## Mathematics

pi(a|s) is a distribution. V^pi(s)=E_pi[G_t|s_t=s], Q^pi(s,a)=E_pi[G_t|s_t=s,a_t=a]. The advantage A=Q-V measures how much better an action is than average.

## Real-world engineering application

Choose policy-based methods for continuous or stochastic policies, value-based methods for discrete actions. In actor-critic systems keep separate networks or a shared backbone with two heads.

## Implementation notes

```python
advantage = q_value - state_value
```

## Failure analysis and debugging

Treating V as a reward-to-go without discounting. Using a stale policy when computing advantages. Confusing on-policy and off-policy values.

## References and further reading

Sutton & Barto Ch.3-4.

## Experiment

Open the interactive visualisation attached to this lesson (type: `q_heatmap`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
