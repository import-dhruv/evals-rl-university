## Concept

SFT dataset quality dominates most training failures. Preparation includes filtering, deduplication, length control, toxicity checks and format normalisation.

## Mathematics

Filter by a quality score, remove near-duplicates with MinHash or embeddings, and stratify by task type. Track the distribution of response lengths and refusal rates. Every transformation should be reproducible from a script.

## Real-world engineering application

Keep raw and processed versions with checksums. Sample and manually review 100 items before training. Document licensing and PII handling.

## Implementation notes

```python
items = filter_quality(raw); items = dedup(items); assert reviewed_sample(items)
```

## Failure analysis and debugging

Training on scraped low-quality content. Duplicates causing memorisation. A response-length distribution so skewed that the model learns to be verbose.

## References and further reading

None — engineering practice; Hugging Face dataset documentation.

## Experiment

Open the interactive visualisation attached to this lesson (type: `per_case_table`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
