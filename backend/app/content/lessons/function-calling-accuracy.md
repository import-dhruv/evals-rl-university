## Concept

Function-calling accuracy checks that a model emits a valid call to the intended function with correctly typed arguments. It combines schema compliance and semantic argument correctness.

## Mathematics

For each case, compare predicted call (f_hat, a_hat) to reference (f, a). Accuracy = 1[f_hat=f] * 1[a_hat matches a up to declared equivalence]. Report tool accuracy and argument accuracy separately.

## Real-world engineering application

Use strict schema validation, then check argument values against the environment state. Include cases with missing information where the correct behaviour is to ask a clarifying question rather than call a tool.

## Implementation notes

```python
assert callable_name in registry and schema_is_valid(call)
```

## Failure analysis and debugging

Accepting a syntactically valid call with wrong values. Rejecting equivalent argument forms. Allowing hallucinated tool names because the harness ignores unknown calls.

## References and further reading

Official OpenAI/Anthropic function-calling documentation; AgentBench arXiv:2308.03688.

## Experiment

Open the interactive visualisation attached to this lesson (type: `trajectory`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
