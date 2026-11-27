## Concept

Vectors, matrices and dot products represent states, value weights and policy parameters. Function approximation and policy gradients are linear-algebra operations at heart.

## Mathematics

A matrix A in R^{m x n} maps vectors from R^n to R^m. The dot product w^T x is a linear function approximator. Matrix inversion solves linear systems but should be avoided for large systems in favour of iterative methods.

## Real-world engineering application

Implement small operations with NumPy before relying on a framework. Check shapes at every step; most RL implementation bugs are shape errors.

## Implementation notes

```python
v = W @ x + b  # shape check: (m,n) @ (n,) -> (m,)
```

## Failure analysis and debugging

Confusing row and column vectors. Using an inverse when a solve is numerically stable. Broadcasting that silently changes intended shapes.

## References and further reading

Goodfellow, Bengio & Courville, *Deep Learning*, Ch.2.

## Experiment

Open the interactive visualisation attached to this lesson (type: `none`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
