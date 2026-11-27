## Concept

Monitoring tracks quality signals after deployment: input drift, output quality proxies, refusal rates, latency and user feedback. It detects that the offline eval no longer represents reality.

## Mathematics

Compute population stability index between live and eval input distributions. Track metric proxies with control charts and trigger alerts on sustained shifts, not single points.

## Real-world engineering application

Sample live traffic for human or judge review on a fixed schedule. Correlate proxy shifts with reviewed quality so alert thresholds are grounded in real failures.

## Implementation notes

```python
psi = sum((p_live-p_eval)*log(p_live/p_eval))
```

## Failure analysis and debugging

Alerting on every small fluctuation. Using only latency and error rate as quality signals. Never reviewing sampled outputs.

## References and further reading

None — production ML practice; Sculley et al. NeurIPS 2015.

## Experiment

Open the interactive visualisation attached to this lesson (type: `dashboard`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
