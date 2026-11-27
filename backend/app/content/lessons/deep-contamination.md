# Deep dive: contamination detection engineering

## What contamination means

A benchmark item is contaminated if information about it entered model training. This includes exact copies, paraphrases, translated versions, answer keys in scraped repositories, and benchmark code that was indexed with its test data. Contamination invalidates the interpretation of a score as generalisation; it does not necessarily make the score low.

## N-gram overlap detection

For item $q$ with token sequence $t_1..t_m$, define the k-gram set $N_k(q)=\{(t_i,\dots,t_{i+k-1})\}$. Against corpus $C$,

$$
O_k(q,C)=\frac{|N_k(q)\cap N_k(C)|}{|N_k(q)|}.
$$

Use several $k$ (8, 13, 20) and report the distribution over items, not just a mean. High overlap flags an item for review; low overlap does not clear it because a model may have seen a paraphrase. Hash n-grams for efficient lookup at corpus scale; MinHash estimates Jaccard similarity when exact sets are too large.

## Canary tokens

Insert a unique random string into a small set of held-out items and query the model on a prefix. If it reproduces the canary significantly above chance, the dataset was likely in training. Statistical test: compare canary reproduction rate to a control set of novel random strings. This is a sound signal when the canary was published only in the protected dataset.

## Memorisation probes

Ask the model to complete the benchmark answer with and without the question. If it produces the exact reference without the prompt, that is direct evidence of memorisation. More subtle probes vary the phrasing while keeping the answer fixed; a sharp accuracy drop on paraphrases suggests surface memorisation rather than capability.

## Near-duplicate detection within the benchmark

Contamination can also be internal: train and test splits sharing near-duplicates inflate scores. Use embedding similarity with a threshold calibrated on a labelled sample of duplicate pairs. Report the number of cross-split pairs above threshold before freezing the split.

## Worked example

A 500-item QA benchmark. 13-gram overlap above 0.8 flags 43 items (8.6%). Manual review confirms 12 exact copies, 18 paraphrases and 13 coincidences. Canary probes on a 20-item subset show reproduction above control for 9 items. The benchmark version is frozen after removing the 30 confirmed items; a new checksum is published. All historical scores must be re-run on the new version — they are not comparable to the cleaned benchmark.

## Engineering protocol

1. Run overlap detection before every release and every new model evaluation.
2. Keep a hidden test set that is never queryable through a public API.
3. Log access to hidden sets and rate-limit scoring endpoints.
4. Publish the audit: thresholds, flagged counts, manual review outcomes.
5. Rotate hidden sets periodically and measure score drops — a large drop suggests prior overfitting.

## Failure modes

Treating overlap as proof rather than a flag. Publishing answers in open-source evaluation code. Allowing unlimited leaderboard submissions with per-example feedback, which turns the hidden set into a training set. Using one canary string across many datasets.

## Experiment in this platform

Use the n-gram overlap exercise attached to the benchmark engineering lesson. Then run the benchmark lab with a deliberately corrupted reference set and observe how per-case records expose contamination-like mismatches. Explain why an aggregate score would have hidden the problem.

## References

- HELM, arXiv:2211.09110.
- SWE-bench, arXiv:2310.06770.
- Deng et al., *Are We Done with Object Recognition?* (2020) on dataset contamination.
