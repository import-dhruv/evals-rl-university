## Concept

Optimization chooses parameters that minimise a loss. RL uses stochastic gradient descent variants, momentum and adaptive methods such as Adam.

## Mathematics

SGD update: theta <- theta - eta grad L_batch. Momentum accumulates a velocity v <- beta v + grad. Adam normalises by running estimates of gradient moments: theta <- theta - eta * m_hat / (sqrt(v_hat)+eps).

## Real-world engineering application

Log gradient norms and learning rates, not just loss. Decrease the learning rate when the loss plateaus or gradients oscillate. Warm up large-batch training.

## Implementation notes

```python
optimizer.step(); optimizer.zero_grad()
```

## Failure analysis and debugging

Using a learning rate tuned on a different batch size. Forgetting to zero gradients between steps. Adam's epsilon dominating when gradients are tiny.

## References and further reading

PyTorch optim documentation; Goodfellow et al. Ch.8.

## Experiment

Open the interactive visualisation attached to this lesson (type: `gd_path`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
