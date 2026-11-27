## Concept

Tool-use evaluation measures whether an agent calls the right tool with the right arguments at the right time. It covers tool selection, schema validity and the effect of tool results on the final answer.

## Mathematics

Score a trajectory tau as a sequence of calls c_t. Define selection accuracy = correct tool / calls, argument accuracy = valid arguments / calls, and task success = final state satisfies goal. These are complementary, not interchangeable.

## Real-world engineering application

Log every call with arguments and results. Validate calls against JSON Schema before execution, and inject controlled tool failures to test recovery. Compare against a scripted oracle that uses the minimal tool sequence.

## Implementation notes

```python
valid = jsonschema.validate(args, tool.schema)  # before execution
```

## Failure analysis and debugging

Counting a correct final answer as success even when the agent used forbidden tools. Ignoring malformed calls that were silently corrected by the harness. Testing only the happy path.

## References and further reading

AgentBench arXiv:2308.03688; SWE-bench arXiv:2310.06770.

## Experiment

Open the interactive visualisation attached to this lesson (type: `trajectory`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
