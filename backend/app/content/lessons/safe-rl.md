## Concept

Safe RL optimises performance subject to constraints on unsafe behaviour. It is essential in physical systems and user-facing products.

## Mathematics

Constrained MDP: maximise E[R] subject to E[C] <= c for cost signals C. Constrained policy optimisation uses Lagrangian methods with a learned cost value.

## Real-world engineering application

Report reward and constraint violation separately. Test under distribution shift and with adversarial states; a policy that is safe on average may fail in rare states.

## Implementation notes

```python
loss = reward_loss + lam*(cost - limit).clamp(min=0)
```

## Failure analysis and debugging

Treating average safety as worst-case safety. Tuning the Lagrangian multiplier after seeing test results. Ignoring rare catastrophic events.

## References and further reading

Wachi & Sui, arXiv:2003.01202 on safe RL in language models.

## Experiment

Open the interactive visualisation attached to this lesson (type: `none`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
