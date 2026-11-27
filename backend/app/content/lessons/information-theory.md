## Concept

Entropy, cross-entropy and KL divergence quantify uncertainty and surprise. They appear directly in RLHF (KL to a reference policy) and in exploration bonuses.

## Mathematics

Entropy H(X) = -sum p(x) log p(x). Cross-entropy H(p,q) = -sum p log q. KL(p||q) = sum p log(p/q) >= 0, with equality only when p=q. Mutual information I(X;Y)=H(X)-H(X|Y).

## Real-world engineering application

Use KL as a trust-region penalty and entropy bonuses to delay policy collapse. Estimate KL from sampled log-probabilities rather than enumerating the vocabulary.

## Implementation notes

```python
kl = (p*(p.log()-q.log())).sum()
```

## Failure analysis and debugging

Treating KL as symmetric. Estimating KL from too few samples, giving a biased low value. Using natural log in one place and log2 in another.

## References and further reading

Cover & Thomas, *Elements of Information Theory*.

## Experiment

Open the interactive visualisation attached to this lesson (type: `none`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
