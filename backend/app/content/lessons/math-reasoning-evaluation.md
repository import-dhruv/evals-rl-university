## Concept

Math reasoning evaluation checks whether a model solves problems correctly, usually by parsing a final answer and comparing with ground truth. It needs robust answer extraction and contamination controls.

## Mathematics

Report pass@1 and pass@k with confidence intervals. Normalise answers (fractions, decimals, equivalences) via a checker rather than string equality. Stratify by difficulty and topic.

## Real-world engineering application

Use symbolic checkers where possible. Hold out a private test split. Report the answer-extraction failure rate so parsing errors are not counted as reasoning errors.

## Implementation notes

```python
correct = sympy.simplify(answer - reference) == 0
```

## Failure analysis and debugging

Marking an equivalent answer wrong because of formatting. Counting extraction failures as model failures. Training on the evaluation set.

## References and further reading

Cobbe et al. GSM8K arXiv:2110.14168; DeepSeekMath arXiv:2402.03300.

## Experiment

Open the interactive visualisation attached to this lesson (type: `per_case_table`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
