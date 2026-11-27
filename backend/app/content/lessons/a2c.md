## Concept

A2C is the synchronous, deterministic variant of asynchronous advantage actor-critic. Multiple workers collect rollouts and the gradient is applied after each batch.

## Mathematics

Uses n-step advantages and an entropy bonus: L = L_policy + c_v L_value - c_e H(pi). Synchronous updates avoid stale gradients from asynchronous workers.

## Real-world engineering application

Sweep the entropy coefficient to control exploration collapse. Compare wall-clock and sample efficiency against A3C on the same machine.

## Implementation notes

```python
loss = policy_loss + 0.5*value_loss - 0.01*entropy
```

## Failure analysis and debugging

Treating A2C as a different objective from actor-critic; it is an implementation choice. Too small entropy bonus causing premature determinism.

## References and further reading

Mnih et al., arXiv:1602.01783.

## Experiment

Open the interactive visualisation attached to this lesson (type: `gd_path`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
