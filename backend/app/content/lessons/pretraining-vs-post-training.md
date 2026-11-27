## Concept

Pretraining learns broad statistical structure from massive unlabelled corpora; post-training adapts the model to instructions, preferences and deployment constraints. The objectives, data and evaluation are different.

## Mathematics

Pretraining minimises next-token NLL over trillions of tokens. SFT minimises NLL on curated demonstrations. Preference training optimises a comparison-based objective. Each stage can degrade capabilities from earlier stages if data is narrow.

## Real-world engineering application

Evaluate general capability after every stage, not only the target task. Keep a small replay of general data when fine-tuning to reduce catastrophic forgetting.

## Implementation notes

```python
loss = -log pi_theta(y_t | context)  # both stages, different data
```

## Failure analysis and debugging

Assuming post-training adds knowledge rather than reshaping behaviour. Evaluating only on the fine-tuning distribution. Losing base-model capabilities without noticing.

## References and further reading

Ouyang et al., arXiv:2203.02155.

## Experiment

Open the interactive visualisation attached to this lesson (type: `none`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
