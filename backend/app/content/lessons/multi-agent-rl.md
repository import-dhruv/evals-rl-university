## Concept

Multi-agent RL studies multiple learning agents interacting in a shared environment. Non-stationarity arises because every agent's policy changes during training.

## Mathematics

Model as a stochastic game with per-agent rewards. Centralised training with decentralised execution is a common compromise. Best-response dynamics may not converge to a stable equilibrium.

## Real-world engineering application

Use self-play with opponent sampling, track exploitability in matrix games, and evaluate against held-out opponents. Log joint trajectories.

## Implementation notes

```python
obs_joint = env.observe(); actions = [pi_i(obs_i) for i in agents]
```

## Failure analysis and debugging

Assuming single-agent convergence guarantees apply. Overfitting to one opponent. Reward structures that encourage collusion or sabotage.

## References and further reading

Vinyals et al., arXiv:1912.06680; Yang & Wang, arXiv:1911.01494.

## Experiment

Open the interactive visualisation attached to this lesson (type: `none`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
