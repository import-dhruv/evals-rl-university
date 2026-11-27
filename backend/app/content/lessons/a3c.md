## Concept

A3C runs multiple actor-learners in parallel threads, each interacting with its own environment copy and applying gradients asynchronously. It was an early solution to correlated RL data without a replay buffer.

## Mathematics

Workers maintain local copies of the network and push gradients to a shared global network. Asynchrony decorrelates data but introduces gradient staleness.

## Real-world engineering application

A3C is mostly of historical interest; implement it to understand the design space, then use A2C or PPO for practical work. Compare final performance and hardware utilisation.

## Implementation notes

```python
for worker in workers: worker.push_gradients(shared_net)
```

## Failure analysis and debugging

Stale gradients from slow workers. Non-reproducible results from unsynchronised seeds. Assuming more threads always improves sample efficiency.

## References and further reading

Mnih et al., arXiv:1602.01783.

## Experiment

Open the interactive visualisation attached to this lesson (type: `none`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
