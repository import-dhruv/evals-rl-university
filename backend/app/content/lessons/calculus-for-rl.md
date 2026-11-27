## Concept

Derivatives describe how a small parameter change affects a loss or objective. Gradients generalise derivatives to many parameters and are the engine of policy optimisation.

## Mathematics

The chain rule d/dx f(g(x)) = f'(g(x)) g'(x) is what backpropagation implements. Partial derivatives form the gradient. The directional derivative along v is v^T grad f.

## Real-world engineering application

Check analytic derivatives against finite differences routinely. Plot a 1-D slice of the objective to see whether the step size is sensible.

## Implementation notes

```python
grad = (f(x+eps)-f(x-eps))/(2*eps)
```

## Failure analysis and debugging

Sign errors in the chain rule. Forgetting to differentiate through a composed policy. Assuming a critical point is a minimum.

## References and further reading

Goodfellow et al., Ch.4; the gradient-descent lesson.

## Experiment

Open the interactive visualisation attached to this lesson (type: `gd_path`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
