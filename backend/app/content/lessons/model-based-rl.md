## Concept

Model-based RL learns a dynamics model and plans through it, potentially achieving far better sample efficiency than model-free methods. The price is model error compounding over long rollouts.

## Mathematics

Learn f_hat(s,a)->s' and r_hat. Plan with MPC or use simulated rollouts for policy training. Compile error grows roughly with horizon; short-horizon rollouts or latent models mitigate it.

## Real-world engineering application

Validate the model one step at a time before planning. Compare model rollout predictions to real trajectories at increasing horizons. Use ensembles to quantify epistemic uncertainty.

## Implementation notes

```python
pred_s2 = ensemble_mean([f_i(s,a) for f_i in models])
```

## Failure analysis and debugging

Trusting a model beyond its data support. Compounding errors in long rollouts. Failing to validate the reward model separately from dynamics.

## References and further reading

Sutton & Barto Ch.8; Chua et al. PETS arXiv:1805.12114.

## Experiment

Open the interactive visualisation attached to this lesson (type: `none`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
