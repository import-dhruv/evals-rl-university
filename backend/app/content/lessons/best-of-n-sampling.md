## Concept

Best-of-N sampling draws N outputs and selects the highest-scoring one. It trades inference compute for quality and is a key form of test-time scaling.

## Mathematics

If each sample succeeds with probability p, pass@N = 1-(1-p)^N. With a verifier, selection accuracy depends on verifier precision. The effective policy is pi tilted by reward.

## Real-world engineering application

Plot quality versus N and versus inference cost. Compare against a trained policy at matched compute. Audit the verifier on adversarial wrong answers.

## Implementation notes

```python
p_pass_n = 1-(1-p)**n
```

## Failure analysis and debugging

Assuming gains come from training. Ignoring verifier errors that select confidently wrong outputs. Reporting pass@N without the verifier details.

## References and further reading

Cobbe et al., arXiv:2110.14168.

## Experiment

Open the interactive visualisation attached to this lesson (type: `best_of_n`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
