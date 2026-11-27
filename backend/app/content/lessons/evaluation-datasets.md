## Concept

An evaluation dataset is a labelled collection of cases that operationalises the capability you claim to measure. It needs a schema, provenance, licensing information, version and checksum. A dataset without these is not reproducible evidence.

## Mathematics

Let D = {(x_i, y_i*, w_i)} where w_i is an optional weight or cohort tag. The population statistic is E_D[m], estimated by the sample mean. Stratification by cohort reduces variance when subgroups are small but important.

## Real-world engineering application

Split into development, test and hidden test sets before tuning anything. Record the collection procedure, filtering rules and deduplication method. Attach a SHA-256 checksum so a result can be tied to exact bytes.

## Implementation notes

```python
import hashlib, json
def checksum(items):
    return hashlib.sha256(json.dumps(items, sort_keys=True).encode()).hexdigest()
```

## Failure analysis and debugging

Scraping benchmark answers from the model's training corpus, keeping no version, or repeatedly tuning on the test set. Duplicate near-identical cases inflate sample size without adding information.

## References and further reading

See the dataset validation lab in this platform, plus HELM (arXiv:2211.09110) for a large-scale example.

## Experiment

Open the interactive visualisation attached to this lesson (type: `per_case_table`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
