## Concept

The classical RLHF pipeline has three stages: supervised fine-tuning, reward modelling from preferences, and policy optimisation against the reward under a KL constraint. Each stage has its own dataset and evaluation.

## Mathematics

Stage 1: SFT on demonstrations. Stage 2: fit r_phi with Bradley-Terry likelihood. Stage 3: maximise E[r_phi] - beta KL(pi||pi_ref) with PPO. The reference policy is the SFT model.

## Real-world engineering application

Evaluate after SFT, after reward modelling (held-out preference accuracy) and after PPO (human win rate). Freeze all datasets before stage 3.

## Implementation notes

```python
reward = rm(prompt, response); objective = reward - beta*kl(pi, ref)
```

## Failure analysis and debugging

Skipping stage 1 and optimising from the base model. Reusing the SFT set as the preference test set. Ignoring KL growth during PPO.

## References and further reading

Ouyang et al., arXiv:2203.02155.

## Experiment

Open the interactive visualisation attached to this lesson (type: `rlhf_flow`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
