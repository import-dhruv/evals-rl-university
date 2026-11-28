# 15. How do we know it works? Evaluation from first principles

## A story to start

You buy a ruler to measure a table. Before trusting it, you check it against a known length. If your ruler says 100 cm for a metre stick, you trust it more.

AI evaluation is the same activity: measuring something with an instrument that might be wrong. The "ruler" might be a test set, a metric, a judge model or a human annotator. Each can be warped.

Evaluation is not a final formality. It is the measurement science that tells you whether any claim is allowed.

## Step 1: decide what you are measuring

Suppose someone says "this model is better". Better at what? Answering facts? Being safe? Being brief? Handling long conversations?

A vague claim cannot be measured. The first step is always to name a **construct** — the property you claim to measure — in plain words. "Better at short factual questions about science" is a construct. "Smarter" is not.

Once the construct is named, tasks are chosen to represent it. If you claim reasoning but test only spelling, your ruler measures the wrong thing.

## Step 2: build tasks

A **test case** has an input, an expected answer or rule, and metadata such as difficulty and topic. A collection of cases is a **dataset**.

Cases should be:

- **diverse** — covering the construct, not just easy examples,
- **fresh** — not leaked into training,
- **stable** — versioned with a checksum so results can be reproduced,
- **inspectable** — you can look at individual failures.

A single score hides almost everything. Saving per-case results is what lets you discover that the benchmark is really testing formatting.

## Step 3: choose a scoring rule

If the answer is exact, like "56", compare strings after a documented normalisation (lowercase, strip punctuation). This is **exact match**.

If answers can vary, use a rubric: a list of observable criteria. A judge — human or language model — scores each criterion. A rubric like "mentions the correct error code" is far more reliable than "is helpful".

If there are two systems, ask which is better on the same prompt. **Pairwise comparison** is easier for humans and maps neatly onto preference models.

## Step 4: remember that every score is an estimate

Ten questions is a tiny sample. A model scoring 8/10 might really be anywhere from roughly 0.5 to 0.95 if you repeated with different questions. We quantify this with a **confidence interval**: a range of plausible true scores.

The bootstrap from chapter 2 gives a simple way to build one. Resample your cases many times, recompute the score, and look at the spread.

Reporting a score without uncertainty is like reporting a height without saying whether you used a ruler or a guess.

## Step 5: compare paired, not side by side

If two models answer the same questions, compare them on those exact questions. Count:

- $b$: questions A got right and B missed
- $c$: questions B got right and A missed

If $b=10$ and $c=0$, A is clearly better. If $b=5$ and $c=4$, the difference is a coin flip. The exact test based on these counts is called **McNemar's test**. Using the same cases cancels the difficulty of questions, giving a much sharper comparison.

## Step 6: human and automatic judges

Humans are costly, slow and noisy; language-model judges are cheap and scale, but carry biases:

- **position bias**: preferring the first answer,
- **verbosity bias**: preferring longer answers,
- **self-preference**: preferring their own model family.

The fix is calibration. Have humans and judges score the same cases, compute **Cohen's kappa** (agreement corrected for chance), and fix the rubric when agreement is poor. Run every pair in both orders. Re-check after any judge upgrade.

A judge is an instrument. Instruments need calibration certificates.

## Step 7: contamination

If benchmark answers were in training data, a high score may be memorisation. Check overlap between benchmark text and training corpora, use hidden sets that developers cannot query, and publish a checksum. Contamination does not always produce obviously suspicious results — it quietly makes everything look better.

## Step 8: reliability and saturation

Split the cases into two halves and see whether model rankings agree across halves. If they do not, the benchmark is too small or too noisy.

If every model scores 99%, the benchmark is **saturated** — it can no longer distinguish systems. Add harder cases or retire it.

## Step 9: a complete evaluation loop

1. Name the construct.
2. Freeze a versioned dataset and scorer.
3. Run the model with a fixed seed and recorded config.
4. Save per-case results.
5. Compute score and interval.
6. Compare to a baseline with paired tests.
7. Inspect failures manually.
8. Publish the manifest: dataset hash, model version, prompt hash, seed.

This loop is the engineering version of the scientific method.

## A tiny experiment you can do

Take ten questions. Ask a friend to answer them twice on different days. Compare scores. If they differ a lot, your "test" is noisy — and you have just discovered why one evaluation run is not evidence.

## Glossary

- **Construct**: the property you claim to measure.
- **Exact match**: score based on identical normalised strings.
- **Rubric**: explicit observable scoring criteria.
- **Calibration**: checking an instrument against a trusted reference.
- **Contamination**: benchmark information leaking into training.
- **Saturation**: scores so high that models can no longer be distinguished.

## References

- HELM, arXiv:2211.09110.
- Zheng et al., arXiv:2306.05685.
