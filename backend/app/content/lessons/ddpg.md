## Concept

DDPG extends deterministic policy gradients to continuous action spaces using an actor-critic architecture, replay and slow target updates. It is the deterministic predecessor of TD3.

## Mathematics

The critic learns Q(s,a); the actor is updated by grad_a Q(s,a)|_{a=mu(s)}. Exploration uses additive noise such as Ornstein-Uhlenbeck or Gaussian noise.

## Real-world engineering application

Normalise observation dimensions, use soft target updates tau ~ 0.005, and worry about Q overestimation — TD3 addresses that weakness.

## Implementation notes

```python
Q_target = r + gamma * Q_target_net(s2, actor_target(s2))
```

## Failure analysis and debugging

Overestimation causing policy collapse. Exploration noise too small to discover actions. Hard target updates causing instability.

## References and further reading

Lillicrap et al., arXiv:1509.02971.

## Experiment

Open the interactive visualisation attached to this lesson (type: `none`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
