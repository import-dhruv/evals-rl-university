## Concept

Search explores a space of reasoning paths; a verifier selects among them. The combination can outperform a single sampled trace at the cost of inference compute.

## Mathematics

Algorithms include best-of-N, beam search, MCTS and lookahead search. Verifiers can be outcome or process models. Search quality depends critically on verifier calibration.

## Real-world engineering application

Evaluate search with a fixed compute budget and a held-out verifier set. Log which candidates the verifier rejects and whether correct answers were ever sampled.

## Implementation notes

```python
candidates = sample(pi, N); best = verifier.rank(candidates)[0]
```

## Failure analysis and debugging

Verifier exploiting surface features. Search that finds solutions the verifier rejects. Reporting pass@k as if search were free.

## References and further reading

Cobbe et al., arXiv:2110.14168; Lightman et al. arXiv:2311.18702.

## Experiment

Open the interactive visualisation attached to this lesson (type: `best_of_n`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
