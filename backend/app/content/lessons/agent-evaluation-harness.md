## Concept

An agent evaluation harness runs an agent in an environment, records its trajectory, and scores the outcome. Unlike a single-turn LLM eval, you must handle state, tool calls, partial failures, and long horizons.

A trajectory is a sequence $\tau = (s_0, a_0, o_1, s_1, \dots, a_T, s_T)$ where actions may be tool calls and observations may be tool results. Evaluation has three layers:

1. **Outcome success:** did the task complete? (binary or graded)
2. **Process quality:** was the path efficient, safe, and robust?
3. **Trajectory validity:** were tool calls well-formed, were constraints respected?

## Mathematics

Task success over $N$ independent runs is estimated by $\hat{p} = k/N$ with standard error $\sqrt{\hat{p}(1-\hat{p})/N}$. For 1,000 runs at $\hat{p}=0.9$, the 95% interval is roughly ±1.9 points. Long-horizon reliability compounds: if a task needs $L$ steps each succeeding with probability $q$, end-to-end success is $q^L$. At $q=0.99$ and $L=100$, that is only 37%.

This is why per-step success rate is a misleading headline metric for long-horizon agents.

## Interactive visual

The trajectory view plots a gridworld agent's path from start to goal, with the Q-value heatmap underneath. You can see *where* the policy fails, not just whether it succeeded.

## Engineering application

A production harness needs timeouts, tool-call schemas, checkpointing, and deterministic environment seeds. Store every step so failures can be replayed. Separate environment bugs from agent bugs by running a scripted oracle policy first.

## Code

```python
def run_episode(agent, env, max_steps=50):
    state = env.reset()
    trajectory = []
    for _ in range(max_steps):
        action = agent.act(state)
        state, reward, done, info = env.step(action)
        trajectory.append((action, reward, info))
        if done:
            break
    return {"success": done, "steps": len(trajectory), "trajectory": trajectory}
```

## Experiment

Run the `q_learning` experiment and inspect the trajectory artifact. Change `slip` to 0.3 and compare success rates: environment stochasticity is an agent-evaluation variable, not a nuisance.

## Failure modes

- Reward hacking through environment loopholes (the agent "wins" without doing the task).
- Non-deterministic environments making runs incomparable.
- Scoring only the final state and ignoring destructive intermediate actions.
- Under-sampling: 20 runs cannot support a claim about reliability.

## References

- SWE-bench, arXiv:2310.06770.
- WebArena, arXiv:2307.13854.
- AgentBench, arXiv:2308.03688.
