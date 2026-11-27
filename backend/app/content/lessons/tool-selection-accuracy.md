## Concept

Tool selection accuracy isolates whether the agent chooses the appropriate tool for the current subgoal. It is distinct from argument correctness and final success.

## Mathematics

At step t with candidate tools C and oracle tool c*, accuracy = 1[c_hat = c*]. Macro-average across tool types to avoid domination by frequent tools. Confusion matrices show which tools are confusable.

## Real-world engineering application

Create cases where several tools are plausible but only one can succeed, and include 'no tool needed' cases. Report selection accuracy conditional on the subgoal type.

## Implementation notes

```python
acc = mean(chosen == oracle_tool for each step)
```

## Failure analysis and debugging

Scoring tool use only when the final answer is correct. Ignoring unnecessary calls. Using a tool distribution so skewed that accuracy is trivial.

## References and further reading

AgentBench arXiv:2308.03688.

## Experiment

Open the interactive visualisation attached to this lesson (type: `trajectory`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
