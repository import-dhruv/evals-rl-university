## Concept

SAC maximises expected reward plus entropy, encouraging exploration and robustness. It is off-policy and sample-efficient for continuous control.

## Mathematics

J(pi)=sum E[r + alpha H(pi(.|s))]. The soft target uses min twin Q plus alpha times next entropy. Temperature alpha can be tuned automatically to a target entropy.

## Real-world engineering application

Tune or auto-tune alpha, compare against TD3 on the same seed set, and inspect entropy over training to detect collapse.

## Implementation notes

```python
target = r + gamma*(min(Q1,Q2) - alpha*log_pi_next)
```

## Failure analysis and debugging

Treating alpha as a fixed hyperparameter when reward scale changes. Using a deterministic evaluation policy without accounting for the stochastic training policy.

## References and further reading

Haarnoja et al., arXiv:1801.01290.

## Experiment

Open the interactive visualisation attached to this lesson (type: `none`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
