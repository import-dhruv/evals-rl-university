## Concept

Probability theory supplies the language of uncertainty in RL: rewards, transitions and policies are all random. Working fluency with sample spaces, axioms and independence is enough to read any RL derivation.

## Mathematics

A probability space is (Omega, F, P) with P(A union B) = P(A)+P(B) for disjoint events and P(Omega)=1. Conditional probability P(A|B)=P(A and B)/P(B). Independence means P(A and B)=P(A)P(B).

## Real-world engineering application

Simulate before deriving: Monte Carlo estimates of expectations build intuition faster than symbolic manipulation. Use seeded RNGs so simulations are reproducible across experiments.

## Implementation notes

```python
p = sum(outcome_prob[w] for w in event)
```

## Failure analysis and debugging

Treating empirical frequency as exact probability. Assuming independence when outcomes share a latent cause. Confusing P(A|B) with P(B|A).

## References and further reading

Sutton & Barto Ch.1; Grimmett & Welsh, *Probability*.

## Experiment

Open the interactive visualisation attached to this lesson (type: `monte_carlo`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
