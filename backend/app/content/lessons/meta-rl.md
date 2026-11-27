## Concept

Meta-RL trains an agent to adapt quickly to new tasks drawn from a distribution. The product is a learning procedure, not a single policy.

## Mathematics

Optimise E_{task~p(T)}[return after k adaptations]. Gradient-based methods such as MAML learn initial parameters that adapt with a few gradient steps; recurrent methods learn an in-context adaptation mechanism.

## Real-world engineering application

Split tasks into meta-train and meta-test. Measure adaptation curve (return versus number of new-task interactions). Report both pre- and post-adaptation performance.

## Implementation notes

```python
theta_adapt = theta - lr * grad_loss(theta, task_data)
```

## Failure analysis and debugging

Treating meta-test tasks as meta-train. Reporting only final performance without adaptation cost. Assuming the task distribution covers deployment.

## References and further reading

Finn et al., arXiv:1703.03400; Duan et al., arXiv:1611.02779.

## Experiment

Open the interactive visualisation attached to this lesson (type: `none`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
