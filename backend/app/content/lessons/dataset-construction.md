## Concept

Dataset construction is the engineering process of sourcing, filtering, annotating and versioning benchmark items. It dominates benchmark quality more than the scoring code does.

## Mathematics

Maintain a provenance record per item: source, collection date, transforms and annotator. Use stratified sampling to cover difficulty and domain. Deduplicate with exact and near-duplicate detection before splitting.

## Real-world engineering application

Freeze splits before any model evaluation. Store the construction script and checksums so the dataset can be regenerated. Document exclusion criteria explicitly.

## Implementation notes

```python
items = deduplicate(raw, key=lambda x: normalise(x.text))
```

## Failure analysis and debugging

Collecting only easy-to-label items, which biases difficulty. Splitting after deduplication so near-duplicates land in train and test. Losing provenance and therefore licensing information.

## References and further reading

HELM arXiv:2211.09110; SWE-bench arXiv:2310.06770.

## Experiment

Open the interactive visualisation attached to this lesson (type: `per_case_table`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
