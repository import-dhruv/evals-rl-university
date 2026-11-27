## Concept

Almost every learning algorithm in this university reduces to: compute a quantity that measures error, determine how each parameter affects it, and nudge parameters in the direction that reduces error. Gradient descent is that loop.

## Mathematics

For $L(\theta)$, the gradient $\nabla_\theta L$ points in the direction of steepest increase. The update is

$$
\theta_{t+1} = \theta_t - \eta \nabla_\theta L(\theta_t).
$$

The learning rate $\eta$ controls step size. Too large and you diverge; too small and training stalls. For a quadratic $L(\theta)=(\theta-2)^2$ with gradient $2(\theta-2)$, any $\eta < 1$ converges monotonically; $\eta > 1$ diverges.

**Numerical gradient check** is a debugging staple:

$$
\frac{\partial L}{\partial \theta_i} \approx \frac{L(\theta+\epsilon e_i) - L(\theta-\epsilon e_i)}{2\epsilon}.
$$

If your analytic gradient disagrees with this by more than ~1e-5, your implementation is wrong. Use this when implementing backpropagation or a policy gradient from scratch.

## Interactive visual

The gradient-descent visual animates the path of $\theta$ on a 1-D objective with the gradient at each step. Change the learning rate and watch convergence turn into oscillation and then divergence.

## Engineering application

Modern optimisers (SGD with momentum, Adam, AdamW) modify the direction and step size but keep the same interface. Loss curves, gradient norms, and learning-rate schedules are the three diagnostics you need before blaming the model architecture.

## Code

```python
def gd_step(theta, lr, grad_fn):
    return theta - lr * grad_fn(theta)

def numeric_grad(f, theta, eps=1e-5):
    return (f(theta + eps) - f(theta - eps)) / (2 * eps)
```

## Experiment

Implement `numeric_grad` in the exercise and verify it against the analytic gradient of a quadratic and a sine function. Then run the `gradient_descent` experiment with three learning rates and compare final values.

## Failure modes

- Exploding gradients (clamp or normalise).
- Learning rate too high → oscillation; too low → apparent convergence before improvement.
- Forgetting to zero gradients in PyTorch before `backward()`.
- Vanishing gradients in deep networks or long trajectories.

## References

- Goodfellow, Bengio & Courville, *Deep Learning*, Chapter 4.
- PyTorch documentation on `torch.optim` and autograd.
