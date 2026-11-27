## Concept

The return is the total discounted reward an agent expects to collect. Discounting expresses preference for immediate reward and guarantees finite sums in continuing tasks.

## Mathematics

G_t = sum_{k=0}^inf gamma^k r_{t+k+1}. For gamma in [0,1), the bound is r_max/(1-gamma). Larger gamma gives longer effective horizon 1/(1-gamma).

## Real-world engineering application

Tune gamma to the task horizon: too small and the agent ignores distant goals; too close to 1 and value estimates have high variance. Normalise returns when rewards have different scales.

## Implementation notes

```python
G = sum(gamma**k * r for k, r in enumerate(rewards))
```

## Failure analysis and debugging

Using gamma=1 in a continuing task, causing divergence. Assuming a larger gamma always helps. Forgetting to discount bootstrapped values consistently.

## References and further reading

Sutton & Barto Ch.3.

## Experiment

Open the interactive visualisation attached to this lesson (type: `gd_path`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
