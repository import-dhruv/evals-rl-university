## Concept

Reinforcement learning is built on probability. A reward is a random variable, a policy is a conditional distribution over actions, and a return is a sum of random variables. You do not need measure theory — you need to be fluent with expectation, variance, conditional probability, and the law of total expectation.

## Mathematics

For a discrete random variable $X$:

$$
\mathbb{E}[X] = \sum_x x\,p(x), \qquad \operatorname{Var}(X) = \mathbb{E}[(X-\mathbb{E}X)^2].
$$

Linearity of expectation holds regardless of independence:

$$
\mathbb{E}[aX + bY] = a\mathbb{E}[X] + b\mathbb{E}[Y].
$$

The law of total expectation (used constantly in Bellman equations):

$$
\mathbb{E}[Y] = \mathbb{E}_X[\mathbb{E}[Y \mid X]].
$$

The Monte Carlo estimator $\hat{\mu}_n = \frac{1}{n}\sum_i X_i$ is unbiased with variance $\operatorname{Var}(X)/n$. Its standard error falls as $1/\sqrt{n}$ — the square-root law that governs every experiment in this university.

Conditional probability: $P(A\mid B) = P(A \cap B)/P(B)$. Bayes' rule: $P(A\mid B) = P(B\mid A)P(A)/P(B)$.

## Interactive visual

The Monte Carlo visual plots the running sample mean against the analytic expectation. Watch the fluctuations shrink as $1/\sqrt{n}$; switch distributions to see variance change the rate.

## Engineering application

When estimating the value of a policy, you sample trajectories. Knowing the variance tells you how many episodes to run before trusting a comparison between two policies. Variance reduction (baselines, common random numbers) is an engineering lever, not a mathematical curiosity.

## Code

```python
import random
def monte_carlo_mean(sample_fn, n):
    total = 0.0
    running = []
    for i in range(1, n + 1):
        total += sample_fn()
        running.append(total / i)
    return running
```

## Experiment

Implement `monte_carlo_mean` in the exercise. Then run the `monte_carlo` experiment with `n=1000` and `n=100000` and compare the absolute error against the analytic value. The error should shrink roughly tenfold.

## Failure modes

- Confusing sample variance (denominator $n$) with unbiased variance ($n-1$).
- Assuming independence when samples share a random seed or environment state.
- Trusting a Monte Carlo estimate without reporting $n$ or a standard error.

## References

- Sutton & Barto, *Reinforcement Learning: An Introduction*, Chapter 1–2.
- Any standard probability text (e.g. Grimmett & Welsh).
