## Concept

"Model B scored 2 points higher" is not a result until you know whether the difference could be sampling noise. Because evaluation examples and model samples are random, every metric has uncertainty. A responsible comparison reports an effect size **and** an interval or p-value, plus the seed and dataset version.

## Mathematics

**Bootstrap confidence interval.** Resample the $n$ per-example scores with replacement $B$ times, compute the mean each time, and take the $\alpha/2$ and $1-\alpha/2$ quantiles:

$$
\hat{M}^*_{(b)} = \frac{1}{n}\sum_{i=1}^{n} s_{j_i}, \quad j_i \sim \operatorname{Uniform}\{1,\dots,n\}.
$$

The bootstrap makes no normality assumption and works for F1 as well as accuracy.

**Paired t-test.** For paired differences $d_i = s_i^A - s_i^B$, compute $t = \bar{d}/\sqrt{\hat{\operatorname{Var}}(d)/n}$. Pairing removes between-example variance, giving far more power than an unpaired test.

**McNemar's test.** For binary correctness, only discordant pairs matter: $b$ = A right/B wrong, $c$ = A wrong/B right. Under the null, $b \sim \text{Binomial}(b+c, 0.5)$, giving the exact two-sided p-value $2\sum_{i=0}^{\min(b,c)}\binom{b+c}{i}2^{-(b+c)}$.

## Interactive visual

Run `POST /api/evals/compare` with two prediction lists. The response includes bootstrap intervals for each model, an interval for the difference, the paired t statistic, and the exact McNemar p-value. Compare with the visualisation of confidence intervals in the lesson page.

## Engineering application

A release gate should require the entire bootstrap interval of the difference to be positive, not just the point estimate. If the interval crosses zero, collect more examples or accept that the change is unproven. Multiple comparisons (many metrics, many models) require correction — Bonferroni or Benjamini–Hochberg.

## Code

```python
def mcnemar(correct_a, correct_b):
    b = sum(x == 1 and y == 0 for x, y in zip(correct_a, correct_b))
    c = sum(x == 0 and y == 1 for x, y in zip(correct_a, correct_b))
    n = b + c
    return 1.0 if n == 0 else min(1.0, 2 * sum(comb(n, i) for i in range(min(b, c) + 1)) / 2**n)
```

## Experiment

Use the API to compare two model output lists on `sentiment20`. Deliberately make model B wrong on a single example and observe how McNemar reacts (it needs at least one discordant pair to have power). Change the seed and watch the bootstrap interval move.

## Failure modes

- Unpaired tests on paired data — loses power and can reverse conclusions.
- Reporting p-values without effect sizes (large $n$ makes tiny differences "significant").
- Peeking repeatedly at online experiments and stopping when $p < 0.05$.
- Ignoring multiple comparisons across a leaderboard of 50 models.

## References

- Efron & Tibshirani, *An Introduction to the Bootstrap* (1993).
- Dietterich, T. G., *Approximate Statistical Tests for Comparing Supervised Classification Learning Algorithms* (1998).
