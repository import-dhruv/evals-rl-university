## Concept

Computers approximate real numbers. Understanding floating point, conditioning and stability prevents subtle RL bugs such as exploding importance ratios or NaN rewards.

## Mathematics

Float64 has about 16 decimal digits. Subtracting nearly equal numbers causes catastrophic cancellation. Stable softmax subtracts max(x) before exponentiating; stable log-sum-exp avoids overflow.

## Real-world engineering application

Clip probability ratios and rewards, use log-space arithmetic for products of probabilities, and assert finiteness of metrics at each step.

## Implementation notes

```python
z = x - max(x); e = exp(z); softmax = e/e.sum()
```

## Failure analysis and debugging

Computing exp(x) for large x. Accumulating many small float additions without Kahan summation. Dividing by a near-zero standard deviation in advantage normalisation.

## References and further reading

Higham, *Accuracy and Stability of Numerical Algorithms*.

## Experiment

Open the interactive visualisation attached to this lesson (type: `none`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
