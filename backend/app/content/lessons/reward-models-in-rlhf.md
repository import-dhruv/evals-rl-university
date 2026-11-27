## Concept

A reward model maps a prompt-response pair to a scalar that predicts human preference. It is a learned proxy, and its errors become optimisation targets.

## Mathematics

Train on pairwise loss L=-log sigmoid(r(x,y_w)-r(x,y_l)). Evaluate on held-out preference accuracy and calibration. Reward scale is arbitrary; only differences within a prompt matter.

## Real-world engineering application

Use multiple reward models or an ensemble and monitor disagreement. Keep a gold evaluation set that is never used for training. Audit length and formatting correlations.

## Implementation notes

```python
loss = -log(sigmoid(r_w - r_l))
```

## Failure analysis and debugging

Optimising a reward model that is wrong out of distribution. Treating absolute reward across prompts as comparable. Overfitting to preference data quirks.

## References and further reading

Ouyang et al. arXiv:2203.02155; Skalse et al. arXiv:2209.13085.

## Experiment

Open the interactive visualisation attached to this lesson (type: `reward_hacking`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
