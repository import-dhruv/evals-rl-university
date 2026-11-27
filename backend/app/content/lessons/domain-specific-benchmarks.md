## Concept

Domain-specific benchmarks measure capability in a constrained field such as medicine, law or finance. They require expert-defined ground truth and domain realism.

## Mathematics

Report performance by subspecialty and by task type, not only a domain average. Compare to domain expert baselines. Weighted aggregates should reflect the cost distribution of errors in that domain.

## Real-world engineering application

Recruit domain experts to write and review cases, document credential requirements, and obtain data-use approval. Include cases where abstention is the correct behaviour.

## Implementation notes

```python
score = mean(per_specialty_scores)  # report all subgroups too
```

## Failure analysis and debugging

Using general-domain annotators for expert tasks. Ignoring regulatory constraints on data. Reporting a single score that hides dangerous subgroup failures.

## References and further reading

HELM arXiv:2211.09110; domain benchmark literature.

## Experiment

Open the interactive visualisation attached to this lesson (type: `per_case_table`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
