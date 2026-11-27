## Concept

A random variable maps outcomes to numbers. RL uses discrete variables (actions, counts) and continuous ones (rewards, parameters). Expectation and variance are the two summaries used everywhere.

## Mathematics

For discrete X, E[X]=sum_x x p(x); for continuous, E[X]=integral x f(x) dx. Variance Var(X)=E[(X-E X)^2]; standard deviation is its square root. Linearity of expectation does not require independence.

## Real-world engineering application

Model reward and return explicitly as random variables. Plot empirical distributions, not just means — heavy-tailed returns can make means misleading with few samples.

## Implementation notes

```python
mean = sum(x*p[x] for x in values); var = sum(p[x]*(x-mean)**2 for x in values)
```

## Failure analysis and debugging

Assuming normality without checking. Using sample variance with denominator n when an unbiased estimate is needed. Treating a single draw as typical.

## References and further reading

Sutton & Barto Ch.1.

## Experiment

Open the interactive visualisation attached to this lesson (type: `monte_carlo`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
