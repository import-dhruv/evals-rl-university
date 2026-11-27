## Concept

Sampling choices determine the exploration-exploitation balance during training and the quality-cost trade-off at inference. Temperature, top-p, top-k and group size all matter.

## Mathematics

Temperature scales logits before softmax. Top-p keeps the smallest set of tokens whose cumulative probability exceeds p. At inference, pass@k improves with diversity; at training, too much diversity wastes samples.

## Real-world engineering application

Sweep temperature and top-p on a held-out set, report both quality and cost, and keep the settings fixed when comparing models. Use lower temperature for final evaluation.

## Implementation notes

```python
logits = logits/temperature; probs = softmax(top_p_filter(logits, p))
```

## Failure analysis and debugging

Comparing models under different sampling settings. Assuming temperature 0 is always best for evaluation. Using a top-p so small that the model becomes deterministic.

## References and further reading

DeepSeek-R1 arXiv:2501.12948.

## Experiment

Open the interactive visualisation attached to this lesson (type: `best_of_n`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
