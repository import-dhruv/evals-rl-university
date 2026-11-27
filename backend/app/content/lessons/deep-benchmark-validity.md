# Deep dive: benchmark validity and reliability

## Three kinds of validity

A benchmark claims that score $S$ measures capability $C$. **Construct validity** asks whether the tasks operationalise $C$. **Content validity** asks whether the task distribution covers the domain of $C$. **Criterion validity** asks whether $S$ correlates with an independent measure of $C$ (human performance, downstream outcomes). A benchmark can score highly on reliability while being invalid — a perfectly consistent ruler for the wrong quantity.

Write the construct definition *before* collecting tasks. If you cannot state what a high score means in observable behaviour, the benchmark is not yet defined.

## Reliability and the Spearman–Brown correction

Split $n$ items into two halves and compute each model's scores $s^A, s^B$. The Pearson correlation $r$ between halves estimates reliability for a half-length test. Spearman–Brown predicts reliability at full length:

$$
r_{full} = \frac{2r}{1+r}.
$$

If $r=0.4$ for each half, $r_{full}=0.57$ — still poor. To reach $r_{full}=0.9$ you need roughly $k = 0.9(1-0.4)/(0.4(1-0.9)) = 13.5$ times the current item count. This is why 100-item benchmarks rarely support fine-grained ranking.

## Item response theory

IRT models the probability that model $\theta$ answers item $i$ correctly as

$$
P(Y_{ij}=1) = c_i + \frac{1-c_i}{1+\exp(-a_i(\theta_j-b_i))},
$$

where $b_i$ is difficulty, $a_i$ discrimination and $c_i$ guessing. Items with low $a_i$ contribute little information about $\theta$; items whose $b_i$ is far from the population ability are also uninformative. The test information function $I(\theta)=\sum_i a_i^2 p_i(1-p_i)$ tells you where in ability space the benchmark can distinguish models. Reporting a single score without $I(\theta)$ hides the fact that the benchmark may be informative only for weak models.

## Discrimination and saturation

Rank discrimination requires score differences larger than their uncertainty. Define the discrimination ratio

$$
D = \frac{S_{top}-S_{second}}{\sqrt{\mathrm{Var}(S_{top})+\mathrm{Var}(S_{second})}}.
$$

When $D<2$, the leaderboard ordering is not meaningful. Saturation is the special case where the ceiling compresses all scores: add harder items or retire the benchmark rather than reporting decimal-place differences.

## Contamination as a validity threat

If items appear in training data, the benchmark measures recall of the answer rather than the capability. Detect with n-gram overlap

$$
O(q)=\frac{|N_k(q)\cap N_k(C)|}{|N_k(q)|},
$$

and with canary tokens: publish a unique random string in a held-out item and probe whether the model reproduces it. Neither test is conclusive — overlap can be coincidental and canaries can be missed — so combine them with human review and keep hidden sets server-side.

## Worked example

A 200-item benchmark with split-half $r=0.35$. Test-retest on the same models over 5 runs gives score SD 1.2 points. Two frontier models differ by 1.5 points. $r_{full}=2(0.35)/1.35=0.52$, and the difference is only 1.25 SD of the measurement noise. Conclusion: the benchmark cannot support the claimed ranking. Doubling items raises reliability to about 0.68; reaching 0.9 needs roughly 18× the items or a drastic reduction in per-case variance.

## Engineering protocol

1. Publish a dataset card: construct, domain, exclusions, provenance, checksum.
2. Run a scripted oracle and a human baseline before releasing scores.
3. Report split-half reliability, test-retest variance and $I(\theta)$.
4. Audit contamination on every new model version.
5. Version items; never mutate a benchmark without a new version and new baselines.

## Failure modes

Tuning the rubric after seeing model outputs destroys validity. Reporting only the aggregate hides subgroup invalidity — a 'reasoning' benchmark may be valid only for English numeric questions. Releasing answers through a leaderboard API recreates contamination.

## Experiment in this platform

Run the benchmark runner on `qa10`, deliberately flip two predictions, and inspect per-case results. Then compute a bootstrap interval on the difference between two runs. Write an explanation of whether the benchmark could support a 1-point claim at this sample size.

## References

- HELM, arXiv:2211.09110.
- Hambleton, Swaminathan & Rogers, *Fundamentals of Item Response Theory* (1991).
- SWE-bench, arXiv:2310.06770.
