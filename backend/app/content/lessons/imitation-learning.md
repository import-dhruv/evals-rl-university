## Concept

Imitation learning learns a policy directly from expert demonstrations. Behaviour cloning is the simplest form; DAgger addresses covariate shift by collecting corrective demonstrations.

## Mathematics

BC minimises -sum log pi(a_E|s_E). Covariate shift arises because small errors lead to states absent from demonstrations; error compounds roughly quadratically in horizon.

## Real-world engineering application

Collect diverse demonstrations covering recovery states. Use DAgger-style on-policy queries when possible. Report performance as a function of demonstration count.

## Implementation notes

```python
loss = -sum(log(pi(a_E|s_E))) / N
```

## Failure analysis and debugging

Training only on expert success trajectories, so the agent never learns recovery. Reporting training-set action accuracy as task success. Ignoring demonstration bias.

## References and further reading

Pomerleau (1989); Ross et al. DAgger (2011).

## Experiment

Open the interactive visualisation attached to this lesson (type: `none`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
