# Deep dive: agent reliability and trajectory analysis

## Outcome success is not reliability

A single successful run tells you almost nothing about an agent. Reliability is the probability of success over a distribution of tasks, environments and seeds. With $k$ successes in $N$ runs, $\hat p=k/N$ and the Wilson 95% interval is approximately

$$
\frac{\hat p + z^2/2N}{1+z^2/N} \pm \frac{z}{1+z^2/N}\sqrt{\frac{\hat p(1-\hat p)}{N}+\frac{z^2}{4N^2}}.
$$

At $\hat p=0.9, N=20$ the interval is roughly ±0.12. Claims about "90% reliability" from 20 runs are not measurements.

## Horizons and compounding failure

For a task requiring $L$ independent steps each succeeding with probability $q$, success is $q^L$. At $q=0.99$ and $L=100$, success is 37%. Steps are usually positively correlated, so the true product is optimistic; recompute from trajectory logs rather than assuming independence. Estimate the per-step rate from annotations and compare $q^L$ to observed end-to-end success; a large gap means failures are correlated (a shared root cause), which is good news for debugging.

## Process metrics

Define a trajectory $\tau=(s_0,a_0,o_1,\dots,s_T)$. Derive metrics:

- **Invalid action rate**: malformed tool calls / actions.
- **Recovery rate**: failures followed by a changed plan and eventual success, divided by failures.
- **Efficiency**: steps used / optimal steps from a scripted oracle.
- **Forbidden-state visits**: number of times the agent entered a state violating safety constraints.
- **Cost-weighted success**: success / (steps × cost per step).

Outcome-only scoring rewards lucky agents that reach the goal through a destructive path. Process metrics are what make agent evaluation actionable.

## Failure clustering

Cluster failed trajectories by the first divergence from a successful reference trajectory. Common clusters: wrong tool selection, malformed arguments, stale memory, failure to recover after a tool error, and premature termination. Report the cluster distribution, not just a failure count. A single root cause accounting for 40% of failures is a bigger engineering opportunity than a 2-point aggregate improvement.

## Environment determinism

Reliability measurements require frozen environments: seeded initial states, pinned tool versions, and recorded observations. Verify determinism by running a scripted oracle twice; if the oracle's trajectory differs, the harness is not reproducible and all agent measurements are contaminated by environment noise.

## Worked example

1000 runs on a 10-step task; 900 succeed. Naive 95% interval is ±1.9 points. Logged per-step success is $q=0.989$, giving $q^{10}=0.895$ — consistent with observed 0.90, so failures are roughly independent. After clustering, 55% of failures share one cause: a timeout on a specific tool. Fixing that tool raises $q$ to 0.997 and predicted success to 0.970. Process analysis identified a 7-point gain that aggregate evaluation could not localise.

## Experiment in this platform

Run the Q-learning experiment with `slip` 0.0 and 0.3, 5 seeds each. Compare success rate, mean steps and trajectory length. Add a scripted oracle check by inspecting the Q heatmap. Write an explanation of which metric changed first as the environment became stochastic and why.

## References

- SWE-bench, arXiv:2310.06770.
- WebArena, arXiv:2307.13854.
- AgentBench, arXiv:2308.03688.
