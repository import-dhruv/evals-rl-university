## Concept

IPO replaces DPO's logistic loss with a squared difference between implicit reward margins and a target. It was proposed to reduce overfitting to noisy preferences.

## Mathematics

IPO loss = (log(pi/pi_ref)_w - log(pi/pi_ref)_l - 1/(2beta))^2. Unlike DPO's -log sigmoid, it does not push rejected probability toward zero indefinitely.

## Real-world engineering application

Compare IPO and DPO on the same preference split with matched beta sweeps. Monitor response length and held-out win rate for both.

## Implementation notes

```python
loss = ((margin - 1/(2*beta))**2).mean()
```

## Failure analysis and debugging

Assuming IPO dominates DPO in all settings. Using the same beta range as DPO without retuning. Ignoring that both are offline.

## References and further reading

Azar et al., arXiv:2310.12036.

## Experiment

Open the interactive visualisation attached to this lesson (type: `dpo_shift`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
