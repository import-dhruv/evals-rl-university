## Concept

Process supervision provides rewards for individual reasoning steps. It gives denser feedback and can localise errors, but requires step-level labels or a trained process reward model.

## Mathematics

A PRM scores prefixes: r(z_{<=t}). The total reward can be a product or sum of step scores. Process rewards must be calibrated so they do not punish valid alternative reasoning paths.

## Real-world engineering application

Annotate step correctness on a sample, train a PRM, and compare against an ORM under matched compute. Use PRM scores to guide search or re-rank traces.

## Implementation notes

```python
score = product(prm(prefix_t) for t in steps)
```

## Failure analysis and debugging

Penalising unconventional but valid solutions. Label noise in step annotations. Assuming a PRM generalises to new problem types.

## References and further reading

Lightman et al., arXiv:2311.18702.

## Experiment

Open the interactive visualisation attached to this lesson (type: `reward_hacking`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
