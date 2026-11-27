## Concept

The reference policy anchors optimisation to a known-good model. KL to the reference prevents the policy from exploiting reward-model errors by drifting into unusual text.

## Mathematics

KL_t is estimated from token log-probabilities: exp(log pi_ratio)*(log pi_ratio - KL_approx) or a k3 estimator. Total KL is the sum or mean over tokens. Beta sets the exchange rate between reward and drift.

## Real-world engineering application

Choose beta on a reward-KL frontier using held-out human evaluation. Log realised KL per token and alert on drift. Keep the reference checkpoint immutable.

## Implementation notes

```python
kl = (ratio - 1 - log_ratio).mean()  # k3 estimator
```

## Failure analysis and debugging

Using a moving reference so KL stays artificially small. Estimating KL from too few samples. Setting beta to zero to maximise reward.

## References and further reading

Ouyang et al. arXiv:2203.02155.

## Experiment

Open the interactive visualisation attached to this lesson (type: `ppo_clip`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
