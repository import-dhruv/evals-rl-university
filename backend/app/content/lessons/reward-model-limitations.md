## Concept

Reward models are imperfect proxies: they saturate, harbour biases and fail out of distribution. Optimising them too hard produces reward hacking.

## Mathematics

Overoptimisation curves show proxy reward rising while gold reward falls. Generalisation gap grows when policy outputs drift from the preference data. Ensembles measure disagreement but do not eliminate error.

## Real-world engineering application

Track gold eval, proxy-gold gap, KL and length. Keep reward models as tools with documented scope, not as ground truth. Run human audits at checkpoints.

## Implementation notes

```python
gap = proxy - gold; if gap rising: stop_optimisation()
```

## Failure analysis and debugging

Treating a reward model as a verifier for facts it was never trained on. Using the same model for training signal and evaluation. Ignoring saturation in proxy scores.

## References and further reading

Gao et al., arXiv:2210.10760; Skalse et al. arXiv:2209.13085.

## Experiment

Open the interactive visualisation attached to this lesson (type: `reward_hacking`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
