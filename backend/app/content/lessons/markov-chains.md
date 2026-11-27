## Concept

A Markov chain is a stochastic process where the next state depends only on the current state. It is the simplest model of state dynamics and underpins MDPs.

## Mathematics

The transition matrix P has rows summing to 1. The n-step distribution is p_0 P^n. A stationary distribution pi satisfies pi P = pi; for finite irreducible aperiodic chains it is unique.

## Real-world engineering application

Simulate chains to see convergence to stationarity, and compute the stationary distribution by eigen-decomposition or power iteration. Compare empirical frequencies to pi.

## Implementation notes

```python
pi = stationary_distribution(P); empirical = counts/counts.sum()
```

## Failure analysis and debugging

Using a transition matrix whose rows do not sum to 1. Assuming stationarity before mixing. Confusing a periodic chain with a converging one.

## References and further reading

None — standard stochastic processes; the Markov chain lab in this platform.

## Experiment

Open the interactive visualisation attached to this lesson (type: `gd_path`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
