## Concept

Contamination is overlap between benchmark items and training data. It inflates scores and invalidates comparisons, especially for popular public benchmarks.

## Mathematics

Compute k-gram or embedding overlap between each benchmark item and candidate training corpora. Flag high-overlap items. For generative models, also probe exact memorisation by prompting with prefixes of the reference answer.

## Real-world engineering application

Keep hidden sets server-side, rotate them, and avoid publishing answers. Report a contamination audit in the benchmark card and re-run it when the model provider changes.

## Implementation notes

```python
flags = [i for i,q in enumerate(items) if overlap(q, corpus) > 0.8]
```

## Failure analysis and debugging

Assuming a new model has not seen a public dataset. Treating overlap as proof rather than a flag. Releasing answers in evaluation code that gets indexed.

## References and further reading

HELM arXiv:2211.09110; SWE-bench arXiv:2310.06770.

## Experiment

Open the interactive visualisation attached to this lesson (type: `per_case_table`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
