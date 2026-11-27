## Concept

N-step methods wait for n rewards before bootstrapping. They interpolate between one-step TD and full Monte Carlo returns, trading bias against variance.

## Mathematics

G_t^{(n)} = r_{t+1}+...+gamma^{n-1} r_{t+n} + gamma^n V(s_{t+n}). For n=1 this is TD; for n reaching termination it is MC.

## Real-world engineering application

Implement with a rolling buffer of the last n transitions. Sweep n from 1 to the episode length and plot learning speed and variance.

## Implementation notes

```python
G = sum(gamma**k * rewards[k] for k in range(n)) + gamma**n * V[s_n]
```

## Failure analysis and debugging

Off-by-one errors in the buffered return. Mixing n-step targets with a different discount convention. Handling episode end before n steps.

## References and further reading

Sutton & Barto Ch.7.

## Experiment

Open the interactive visualisation attached to this lesson (type: `gd_path`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
