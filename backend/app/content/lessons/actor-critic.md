## Concept

Actor-critic methods maintain a policy (actor) and a value estimate (critic). The critic reduces the variance of the policy gradient by providing an advantage estimate.

## Mathematics

The actor is trained on grad log pi(a|s) A(s,a); the critic is trained on TD error squared. The advantage can be one-step TD residual r + gamma V(s') - V(s).

## Real-world engineering application

Share a feature backbone but keep separate optimisers or learning rates. Monitor the critic loss; a poorly fitted critic injects noise into the actor.

## Implementation notes

```python
advantage = r + gamma*V(s2) - V(s); actor_loss = -(logp*advantage).mean()
```

## Failure analysis and debugging

Advantage computed with a stale critic. Gradients flowing from the actor into the critic through shared parameters unexpectedly. Non-stationary targets from a fast-changing policy.

## References and further reading

Sutton & Barto Ch.13.

## Experiment

Open the interactive visualisation attached to this lesson (type: `gd_path`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
