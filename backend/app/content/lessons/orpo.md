## Concept

ORPO combines supervised fine-tuning and preference optimisation in a single objective, using an odds-ratio penalty for dispreferred responses. It removes the need for a separate reference model.

## Mathematics

L_ORPO = L_SFT + lambda * L_OR, where L_OR = -log sigmoid(log odds(y_w|x)/log odds(y_l|x)). The odds ratio compares preferred and dispreferred likelihoods directly.

## Real-world engineering application

Use ORPO when you want a one-stage pipeline. Tune lambda alongside the SFT learning rate and compare to DPO on the same base model.

## Implementation notes

```python
loss = sft_loss + lam * (-log(sigmoid(or_ratio)))
```

## Failure analysis and debugging

Assuming removing the reference model removes the need for a KL constraint. Using a lambda tuned for a different model scale. Ignoring SFT loss weighting.

## References and further reading

Hong et al., arXiv:2403.07691.

## Experiment

Open the interactive visualisation attached to this lesson (type: `dpo_shift`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
