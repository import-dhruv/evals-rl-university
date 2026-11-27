## Concept

Outcome supervision rewards only whether the final answer is correct. It is cheap to label and scales with verifiers, but gives no feedback on which reasoning steps failed.

## Mathematics

Train a verifier V(x,z,y)->[0,1] on final answers; use it for filtering or as a reward. Sparse correctness rewards make credit assignment hard over long traces.

## Real-world engineering application

Combine with best-of-N or rejection sampling to get a learning signal from sparse rewards. Compare sample efficiency with process supervision at equal compute.

## Implementation notes

```python
reward = 1 if verifier(answer) else 0
```

## Failure analysis and debugging

Credit assigned to a wrong step that happened to reach the right answer. Ignoring false positives from the verifier. Assuming outcome rewards scale to open-ended tasks.

## References and further reading

Cobbe et al., arXiv:2110.14168.

## Experiment

Open the interactive visualisation attached to this lesson (type: `reward_hacking`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
