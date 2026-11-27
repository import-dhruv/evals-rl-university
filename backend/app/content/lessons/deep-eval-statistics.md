# Deep dive: statistical theory of evaluation

## Why this matters

An evaluation score is an estimate from a finite sample, not a property of the model. Treating it as a property is the root cause of most false claims in AI evaluation. This lesson derives the statistical machinery you need to decide whether a difference is real, how much data you need, and how to avoid fooling yourself with many comparisons.

## The sampling model

For case $i$, let $Y_i = m(f_\theta(x_i), y_i^*)$ be a per-case score. Assume cases are sampled i.i.d. from a population $\mathcal{D}$ with mean $\mu$ and variance $\sigma^2$. The estimator is $\hat\mu_n = \frac{1}{n}\sum_i Y_i$ with

$$
\mathbb{E}[\hat\mu_n] = \mu, \qquad \operatorname{Var}(\hat\mu_n) = \frac{\sigma^2}{n}.
$$

The standard error $\sigma/\sqrt n$ is the square-root law: halving uncertainty needs four times the data. This alone explains why 50-item benchmarks produce meaningless leaderboard rankings.

When the model is stochastic, there is a second source of variance: $Y_i$ averages over model samples too. If we draw $S$ samples per prompt, total variance decomposes as

$$
\operatorname{Var}(Y) = \underbrace{\operatorname{Var}_{\mathcal{D}}(\mathbb{E}[Y|x])}_{\text{population heterogeneity}} + \underbrace{\mathbb{E}_{\mathcal{D}}[\operatorname{Var}(Y|x)]/S}_{\text{model randomness}}.
$$

Increasing $S$ reduces only the second term. Many practitioner 'variance problems' are actually population heterogeneity that more samples per prompt cannot fix.

## Bootstrap intervals from first principles

The bootstrap treats the empirical distribution $\hat F_n$ as a proxy for $\mathcal{D}$. Draw $B$ resamples of size $n$ with replacement, compute $\hat\mu^{*(b)}$, and use the empirical quantiles. Under regularity conditions the bootstrap distribution converges to the sampling distribution of $\hat\mu$.

```python
def bootstrap_ci(values, B=5000, alpha=0.05, seed=0):
    rng = random.Random(seed)
    n = len(values)
    means = sorted(sum(values[rng.randrange(n)] for _ in range(n)) / n for _ in range(B))
    return means[int(alpha/2*B)], means[int((1-alpha/2)*B)]
```

The bootstrap works for F1 and other nonlinear statistics because it makes no normality assumption. It fails for extreme quantiles with small $n$ and for dependent samples — for the latter use the block bootstrap.

## Paired comparisons

Comparing two models on the same cases is a paired design. Define $d_i = Y_i^A - Y_i^B$. Then

$$
\operatorname{Var}(\bar d) = \frac{\operatorname{Var}(d)}{n}
= \frac{\operatorname{Var}(Y^A) + \operatorname{Var}(Y^B) - 2\operatorname{Cov}(Y^A,Y^B)}{n}.
$$

Because the same cases induce positive correlation between $Y^A$ and $Y^B$, the paired variance is much smaller than the unpaired one. This is why an unpaired t-test on two leaderboard scores can miss a difference that the paired test finds easily.

The paired t statistic is $t = \bar d / \sqrt{\hat{\operatorname{Var}}(d)/n}$. For binary correctness, McNemar's test is exact: only discordant pairs $b$ (A right, B wrong) and $c$ (B right, A wrong) matter, and $b \sim \operatorname{Binomial}(b+c, 1/2)$ under the null.

## Worked example

Evaluate two models on 20 cases. Model A is correct on 14, B on 10. Suppose $b=6$ discordant wins for A and $c=2$ for B. The point estimate of the difference is $(14-10)/20 = 0.20$. McNemar's exact two-sided p-value is $2\sum_{i=0}^{2}\binom{8}{i}2^{-8} = 2(1+8+28)/256 \approx 0.289$. The difference is not significant despite a 20-point gap. With $b=8,c=0$, p = $2/256 = 0.0078$ — a significant difference of the same magnitude. This is the central lesson: discordance structure, not the score gap, determines evidence.

## Multiple comparisons

Running $m$ tests at level $\alpha$ gives family-wise error $1-(1-\alpha)^m$. At $\alpha=0.05$ and $m=20$ that is 64%. Bonferroni uses $\alpha/m$; Benjamini–Hochberg controls the false discovery rate and is more powerful when many hypotheses are tested. Pre-register the primary metric before looking at results; treat every other metric as exploratory.

## Power analysis before the experiment

To detect an effect $\delta$ with probability $1-\beta$ at level $\alpha$, the approximate per-group sample size for a mean difference is

$$
n \approx \frac{2(z_{1-\alpha/2}+z_{1-\beta})^2\sigma^2}{\delta^2}.
$$

For paired binary data replace $\sigma^2$ with $\operatorname{Var}(d)$. Plug in a pilot estimate of discordance; if the required $n$ is 2000 and your benchmark has 200 items, you do not have a result — you have a hint.

## Engineering checklist

1. Store per-case scores with case IDs and seeds; never only aggregates.
2. Choose the primary metric and test before seeing results.
3. Use paired tests on the same cases.
4. Report the effect size and a bootstrap interval alongside the p-value.
5. Correct for multiple comparisons across metrics, models and cohorts.
6. Increase the dataset, not the confidence, when the interval is too wide.

## Failure modes

Repeated peeking at an online experiment inflates false positives; use sequential testing with alpha spending. Bootstrapping a metric with a discontinuous denominator (e.g. F1 with zero predicted positives) can produce degenerate intervals. Reporting only the significant subset of cohorts is cherry-picking.

## Experiment in this platform

Run `POST /api/evals/compare` on two candidate output lists. Inspect the bootstrap interval for the difference, the paired t statistic and the exact McNemar p-value. Change a single prediction to create a new discordant pair and watch how the p-value moves. Submit an explanation of why the score gap did or did not become significant.

## References

- Efron & Tibshirani, *An Introduction to the Bootstrap* (1993).
- Dietterich, T. G., *Approximate Statistical Tests for Comparing Supervised Classification Learning Algorithms* (1998).
- Cohen, J., *Statistical Power Analysis for the Behavioral Sciences* (1988).
