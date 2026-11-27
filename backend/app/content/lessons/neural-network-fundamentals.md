## Concept

A neural network is a composition of linear maps and nonlinearities that approximates functions from observations to values or actions. Understanding shapes, activation choices and loss surfaces is prerequisite to deep RL.

## Mathematics

A layer computes h = sigma(Wx+b). Stacking layers gives a universal function approximator under mild conditions. Training minimises a loss by backpropagation and gradient descent.

## Real-world engineering application

Use small networks first. Inspect activation distributions and gradient norms; dead ReLUs or exploding gradients are common in RL because targets are non-stationary.

## Implementation notes

```python
out = torch.tanh(W2 * torch.relu(W1 * x + b1) + b2)
```

## Failure analysis and debugging

Overparameterising a tabular problem. Forgetting to detach targets, causing gradients through the target network. Normalising inputs differently in train and eval.

## References and further reading

Goodfellow et al., Ch.6; PyTorch documentation.

## Experiment

Open the interactive visualisation attached to this lesson (type: `none`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
