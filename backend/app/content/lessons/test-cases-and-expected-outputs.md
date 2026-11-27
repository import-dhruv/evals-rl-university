## Concept

A test case is the atomic unit of evaluation: an input, an expected output or property, and metadata describing what capability it probes. Expected outputs can be exact strings, sets of acceptable answers, rubrics, or executable checks.

## Mathematics

For graded answers define an equivalence relation ~ on strings, e.g. norm(a) = norm(b). Exact match becomes the indicator of that relation. For open answers use a rubric R(y, y*) returning a score in [0,1].

## Real-world engineering application

Write cases that isolate one failure mode each, include adversarial and boundary examples, and tag them by difficulty and cohort. Store the expected output alongside a rationale so future maintainers understand why it is correct.

## Implementation notes

```python
case = {
  "input": "What is 7x8?",
  "expected": {"one_of": ["56", "fifty-six"]},
  "cohort": "arithmetic",
  "rationale": "Tests multiplication recall, not formatting"
}
```

## Failure analysis and debugging

Ambiguous ground truth, multiple valid answers scored as wrong, and cases that accidentally test formatting rather than capability. Missing edge cases create blind spots that only appear in production.

## References and further reading

Software testing literature: Myers, *The Art of Software Testing*; dataset cards in HELM.

## Experiment

Open the interactive visualisation attached to this lesson (type: `per_case_table`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
