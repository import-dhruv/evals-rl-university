## Concept

Humans provide the gold standard for subjective qualities but are slow, expensive and noisy. Automated metrics and LLM judges scale cheaply but carry systematic bias. The practical solution is a calibrated hybrid: automate the bulk, audit with humans.

## Mathematics

Human agreement sets the ceiling: if two annotators agree at rate a, no automatic judge can reliably exceed that without better task definitions. Measure judge-human agreement with Cohen's kappa and report confidence intervals.

## Real-world engineering application

Design annotation guidelines with examples and edge cases. Sample a stratified audit set, have humans label it, and re-calibrate the judge prompt whenever the model or rubric changes.

## Implementation notes

```python
kappa = (po - pe) / (1 - pe)
```

## Failure analysis and debugging

Treating a judge score as ground truth without a human audit. Ignoring annotator disagreement instead of improving the guideline. Letting the judge see which model produced an answer when self-preference is possible.

## References and further reading

Zheng et al., arXiv:2306.05685; Bavaresco et al., *LLMs instead of Human Judges?* (2024).

## Experiment

Open the interactive visualisation attached to this lesson (type: `judge_bias`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
