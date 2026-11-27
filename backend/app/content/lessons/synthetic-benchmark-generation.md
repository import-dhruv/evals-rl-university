## Concept

Synthetic generation scales benchmarks by programmatically creating items with known answers. It is cheap and controllable but risks narrow, formulaic coverage.

## Mathematics

Sample task parameters theta from a generator G(theta) -> (x, y*). The benchmark distribution is the pushforward of theta; report the generator and parameter ranges so results are interpretable.

## Real-world engineering application

Combine synthetic items with human-written seeds. Validate a sample manually and measure whether models solve by exploiting generator artefacts. Freeze the generator version.

## Implementation notes

```python
for t in sample_params(n): items.append(G(t))
```

## Failure analysis and debugging

Generators that produce ambiguous or trivially solvable items. Leaking the generator logic into training data. Reporting synthetic scores as if they measured natural-world capability.

## References and further reading

None — benchmark engineering practice.

## Experiment

Open the interactive visualisation attached to this lesson (type: `per_case_table`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
