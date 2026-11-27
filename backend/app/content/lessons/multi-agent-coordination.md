## Concept

Multi-agent evaluation measures a system of interacting agents: role specialisation, communication efficiency and failure propagation. Success is a joint property of the system, not of any one agent.

## Mathematics

Model communication as a graph of messages; measure message count, redundancy and information transfer. System success = 1[global goal met]. Compare against a single-agent baseline with equal compute.

## Real-world engineering application

Log all inter-agent messages with timestamps. Evaluate under agent dropouts and contradictory messages. Score both the final outcome and coordination overhead.

## Implementation notes

```python
overhead = messages_used / optimal_messages
```

## Failure analysis and debugging

Attributing system failure to one agent without tracing message flow. Ignoring compute parity. Rewarding verbosity in inter-agent chat.

## References and further reading

AgentBench arXiv:2308.03688; multi-agent RL literature.

## Experiment

Open the interactive visualisation attached to this lesson (type: `trajectory`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
