## Concept

Detection combines proxy monitoring, independent evaluation and behavioural signals. No single signal is sufficient because optimisers exploit measurement blind spots.

## Mathematics

Track the gap between proxy reward and a held-out gold metric. Monitor KL, response length, repetition and refusal patterns. Use statistical process control to distinguish drift from noise.

## Real-world engineering application

Keep a gold reward model or human audit set inaccessible to training. Run regular red-team probes. Treat sudden length increases as an early warning.

## Implementation notes

```python
gap = proxy_score - gold_score; alert if gap grows across checkpoints
```

## Failure analysis and debugging

Using the same reward model as both training signal and detector. Ignoring slow drift. Assuming a high proxy score is evidence of improvement.

## References and further reading

Gao et al., arXiv:2210.10760; Skalse et al. arXiv:2209.13085.

## Experiment

Open the interactive visualisation attached to this lesson (type: `reward_hacking`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
