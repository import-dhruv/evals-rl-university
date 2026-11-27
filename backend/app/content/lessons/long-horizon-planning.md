## Concept

Long-horizon planning requires decisions whose consequences unfold over many steps. Techniques include hierarchical decomposition, model predictive control and search with learned value functions.

## Mathematics

The effective horizon 1/(1-gamma) grows with gamma. Planning error compounds; Monte Carlo tree search uses a learned value to truncate search. Success probability of a naive policy falls as q^L.

## Real-world engineering application

Compare planning algorithms at matched compute budgets. Report success by horizon bucket and analyse where the plan first diverges.

## Implementation notes

```python
best_action = argmax_a Q(s,a) + bonus_uncertainty(s,a)
```

## Failure analysis and debugging

Using a longer horizon than the model can reliably predict. Ignoring branching factor in search cost. Reporting only tasks that completed.

## References and further reading

Sutton & Barto Ch.8; Silver et al. AlphaGo (2016).

## Experiment

Open the interactive visualisation attached to this lesson (type: `trajectory`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
