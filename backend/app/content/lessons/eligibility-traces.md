## Concept

Eligibility traces bridge TD and Monte Carlo methods by assigning credit to recently visited states. They allow learning from a single TD error to propagate backwards.

## Mathematics

An accumulating trace e(s) = gamma lambda e(s) + 1[s_t=s]. TD(lambda) updates all states: V(s) <- V(s) + alpha delta e(s). lambda=0 is TD(0); lambda=1 approaches Monte Carlo.

## Real-world engineering application

Tune lambda alongside alpha; raising lambda often requires lowering alpha. Visualise traces over a trajectory to see which states receive credit.

## Implementation notes

```python
e[s] = gamma*lam*e[s] + 1; V = [v + alpha*delta*trace for v, trace in zip(V,e)]
```

## Failure analysis and debugging

Forgetting to decay traces each step. Using replacing traces when accumulating was intended. Memory blow-up in large state spaces.

## References and further reading

Sutton & Barto Ch.7.

## Experiment

Open the interactive visualisation attached to this lesson (type: `q_heatmap`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
