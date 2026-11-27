## Concept

Contamination occurs when benchmark examples appear in a model's training data. The score then measures memorisation rather than capability, and leaderboard comparisons become invalid.

## Mathematics

Detect n-gram overlap between benchmark items and training corpora. For item q with k-gram set N_k(q), overlap = |N_k(q) cap N_k(C)| / |N_k(q)|. High overlap flags an item for manual review, not automatic exclusion.

## Real-world engineering application

Maintain hidden test sets that are never exposed through public APIs, rotate them, and log access. Report contamination checks in the benchmark card.

## Implementation notes

```python
overlap = len(set(qrams) & set(corpus_grams)) / len(set(qrams))
```

## Failure analysis and debugging

Assuming public benchmarks are clean, ignoring near-duplicate paraphrases, and releasing test answers in a repo that gets scraped into training data.

## References and further reading

HELM arXiv:2211.09110; SWE-bench arXiv:2310.06770.

## Experiment

Open the interactive visualisation attached to this lesson (type: `per_case_table`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
