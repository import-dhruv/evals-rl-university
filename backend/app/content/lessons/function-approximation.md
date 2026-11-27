## Concept

Function approximation replaces tables with parametrised functions so RL can scale to large or continuous state spaces. It also introduces generalisation error and instability absent in tabular methods.

## Mathematics

Approximate Q(s,w) ≈ Q*(s). With linear approximation Q=phi(s)^T w, TD updates move w along phi(s) delta. Nonlinear approximators require gradient-based updates and can diverge with off-policy data.

## Real-world engineering application

Normalise observations, use target networks, and evaluate on held-out states to detect overfitting. Start with linear approximators as a sanity baseline.

## Implementation notes

```python
w += alpha * delta * phi(s)
```

## Failure analysis and debugging

Assuming convergence guarantees from tabular RL carry over. Training on highly correlated sequential data. Using the same network for target and prediction without a target network.

## References and further reading

Sutton & Barto Ch.9; Mnih et al. Nature 2015.

## Experiment

Open the interactive visualisation attached to this lesson (type: `none`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
