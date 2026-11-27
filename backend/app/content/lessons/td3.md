## Concept

TD3 fixes three failure modes of DDPG: overestimation bias, slow policy updates and sensitivity to noise. It uses two critics, delayed actor updates and target policy smoothing.

## Mathematics

Target uses min(Q1,Q2) to reduce positive bias. The actor is updated every d critic steps. Target actions get clipped noise for smoothing.

## Real-world engineering application

Implement the clipped double-Q target first and measure Q overestimation against a single critic. Then add delayed updates and smoothing.

## Implementation notes

```python
target = r + gamma*min(Q1_t(s2,a2), Q2_t(s2,a2))
```

## Failure analysis and debugging

Forgetting to delay the actor. Using the same critic for both Q estimates. Noise scale too large relative to action bounds.

## References and further reading

Fujimoto et al., arXiv:1802.09477.

## Experiment

Open the interactive visualisation attached to this lesson (type: `none`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
