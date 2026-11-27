## Concept

Double DQN reduces overestimation bias by decoupling action selection from value evaluation in the TD target. The online network selects the action; the target network evaluates it.

## Mathematics

Target = r + gamma Q(s', argmax_a Q(s',a;theta); theta^-). This corrects the positive bias caused by taking a max over noisy estimates.

## Real-world engineering application

Compare Q-value magnitudes between DQN and Double DQN on the same environment. Large overestimation that does not translate into reward is the signature Double DQN fixes.

## Implementation notes

```python
action = Q_online(s2).argmax(); target = r + gamma*Q_target(s2)[action]
```

## Failure analysis and debugging

Selecting the action with the target network and evaluating with online, which defeats the purpose. Assuming Double DQN fixes all sources of bias.

## References and further reading

Van Hasselt et al., arXiv:1509.06461.

## Experiment

Open the interactive visualisation attached to this lesson (type: `q_heatmap`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
