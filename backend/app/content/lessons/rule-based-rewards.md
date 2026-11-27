## Concept

Rule-based rewards use deterministic checks instead of learned judges: exact answer match, unit tests, format compliance. They are cheap and harder to game when the checker is sound.

## Mathematics

R = w_correct*1[verified] + w_format*1[format_ok] - w_penalty*1[repetition]. Weights must reflect the relative cost of failures; a format reward that dominates correctness is harmful.

## Real-world engineering application

Unit-test the verifier with known wrong and correct answers. Include penalties for degenerate outputs. Monitor reward components separately.

## Implementation notes

```python
r = 1*correct + 0.1*format_ok - 0.2*repetition
```

## Failure analysis and debugging

Verifier bugs that accept wrong answers. Reward components that trade off against each other. Using a checker that penalises valid alternative formats.

## References and further reading

DeepSeekMath arXiv:2402.03300; DeepSeek-R1 arXiv:2501.12948.

## Experiment

Open the interactive visualisation attached to this lesson (type: `reward_hacking`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
