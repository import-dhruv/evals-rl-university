## Concept

Instruction tuning fine-tunes a pretrained model on prompt-response pairs that demonstrate desired behaviour. It converts a next-token predictor into an assistant that follows instructions.

## Mathematics

Data should cover diverse task types, lengths and refusal cases. Format consistency matters: the model learns the template as part of the behaviour. Loss is typically masked to response tokens only.

## Real-world engineering application

Deduplicate and quality-filter demonstrations, balance task families, and hold out a set that tests unseen instruction types. Evaluate both helpfulness and capability retention.

## Implementation notes

```python
labels = [-100]*len(prompt_ids) + answer_ids
```

## Failure analysis and debugging

Training on a narrow template so the model echoes the format. Including low-quality answers that teach confident errors. Forgetting to mask prompt tokens.

## References and further reading

Wei et al., arXiv:2109.01652; Ouyang et al. arXiv:2203.02155.

## Experiment

Open the interactive visualisation attached to this lesson (type: `none`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
