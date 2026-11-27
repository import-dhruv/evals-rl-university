## Concept

Code reasoning evaluation uses executable tests: generate a program, run it against hidden tests, and score pass/fail. It is objective but sensitive to environment setup.

## Mathematics

Score = fraction of test cases passing; task resolved if all required tests pass. Report timeouts and runtime errors separately from wrong answers.

## Real-world engineering application

Pin dependencies and container images, set per-test timeouts, and sandbox generated code. Dedup problems against training data. Use multiple test sets to detect overfitting to visible tests.

## Implementation notes

```python
resolved = all(run_tests(generated_code, hidden_tests))
```

## Failure analysis and debugging

Tests that are too weak to detect wrong solutions. Flaky environments. Generated code that modifies the test harness.

## References and further reading

SWE-bench arXiv:2310.06770.

## Experiment

Open the interactive visualisation attached to this lesson (type: `trajectory`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
