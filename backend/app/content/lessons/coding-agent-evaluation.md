## Concept

Coding agent evaluation measures whether an agent can resolve a real software issue by producing a patch. Executable tests provide an objective success signal.

## Mathematics

A task is resolved when FAIL_TO_PASS tests flip from failing to passing and PASS_TO_PASS tests remain passing. Report resolution rate with a binomial confidence interval and cost per resolved task.

## Real-world engineering application

Run each patch in a fresh container with pinned dependencies, apply the diff, and execute the test suite with timeouts. Store the full transcript and test output for every attempt.

## Implementation notes

```python
resolved = all(f2p_pass) and all(p2p_pass)
```

## Failure analysis and debugging

Leakage from issue discussions containing the patch. Flaky tests that pass without a real fix. Allowing the agent to modify the test suite.

## References and further reading

SWE-bench arXiv:2310.06770.

## Experiment

Open the interactive visualisation attached to this lesson (type: `trajectory`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
