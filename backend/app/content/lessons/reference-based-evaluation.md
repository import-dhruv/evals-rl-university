## Concept

Reference-based evaluation compares a response to a known good answer. It is appropriate when a canonical answer exists, such as short factual QA or math with a final numeric result. It is less suitable for open-ended writing where many answers are valid.

## Mathematics

Use a similarity or equivalence function sim(y, y*) and report the mean. Exact match after normalisation is the strictest variant; semantic entailment or LLM grading relaxes it. Always log the normalisation policy.

## Real-world engineering application

Build reference answers by consensus among annotators, keep alternate acceptable answers, and use multiple references when possible (recall-oriented scoring against the best matching reference).

## Implementation notes

```python
em = norm(pred) == norm(reference)  # with documented normalisation
```

## Failure analysis and debugging

Penalising correct paraphrases because the reference is phrased differently. Using a single reference for a question with many valid answers. Contamination when references leak into training data.

## References and further reading

None — standard NLP evaluation practice. See exact-match metric in this platform.

## Experiment

Open the interactive visualisation attached to this lesson (type: `per_case_table`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
