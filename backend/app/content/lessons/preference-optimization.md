## Concept

Preference optimization covers reward-model-then-RL (RLHF) and direct methods such as DPO. They optimise the same underlying preference likelihood but differ in where the policy constraint enters.

## Mathematics

RLHF: fit r_phi then optimise E[r]-beta KL. DPO eliminates the explicit reward by substituting the optimal policy identity. Both are sensitive to beta and to the quality of the preference data.

## Real-world engineering application

Compare methods on the same preference split with matched compute. Report win rates against a reference policy using a human or calibrated judge audit.

## Implementation notes

```python
dpo = -log(sigmoid(beta*((logp_w-ref_w)-(logp_l-ref_l))))
```

## Failure analysis and debugging

Assuming DPO is always cheaper end-to-end. Ignoring that offline methods cannot learn from new samples. Comparing methods with different KL budgets.

## References and further reading

Ouyang et al. arXiv:2203.02155; Rafailov et al. arXiv:2305.18290.

## Experiment

Open the interactive visualisation attached to this lesson (type: `dpo_shift`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
