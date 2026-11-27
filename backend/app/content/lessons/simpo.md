## Concept

SimPO uses length-normalised average log-probability as the implicit reward and removes the reference model. It addresses DPO's length bias and reduces memory.

## Mathematics

r(x,y) = (beta/|y|) sum_t log pi(y_t|x,y_<t). Objective: -log sigma(r(x,y_w)-r(x,y_l) - gamma). The target reward margin gamma replaces the reference term.

## Real-world engineering application

Sweep beta and gamma together. Compare response lengths with DPO; length normalisation should reduce verbosity inflation.

## Implementation notes

```python
r = beta/len(y) * sum(logp); loss=-log(sigmoid(r_w-r_l-gamma))
```

## Failure analysis and debugging

Assuming length normalisation is always beneficial. Reusing DPO's beta without retuning. Ignoring that it is still offline.

## References and further reading

Meng et al., arXiv:2405.14734.

## Experiment

Open the interactive visualisation attached to this lesson (type: `dpo_shift`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
