# Deep dive: LLM judge calibration and bias

## The judge as a measurement instrument

An LLM judge is not an oracle; it is a noisy instrument with systematic biases. Treat it exactly as you would a physical measurement device: characterise its bias, variance, linearity and drift, and recalibrate after any change to the device.

## A generative model of judgement

For a pair $(A,B)$, let $s_A, s_B$ be latent quality scores. A judge with biases produces

$$
P(A \succ B) = \sigma\big(\beta(s_A-s_B) + \gamma_{pos} + \gamma_{len}(l_A-l_B) + \gamma_{self}\mathbb{1}[A\in\mathcal{F}_{judge}]\big).
$$

Here $\beta$ is judge sensitivity (discriminativeness), $\gamma_{pos}$ is position bias, $\gamma_{len}$ verbosity bias and $\gamma_{self}$ self-preference. A judge with $\beta \approx 0$ gives near-random decisions regardless of its eloquence. Estimating these coefficients is the calibration problem.

Collect human labels $h_{ij} \in \{A,B,\text{tie}\}$ for a stratified set of pairs, then fit the model by maximum likelihood:

$$
\mathcal{L} = -\sum_{ij}\log P(h_{ij}\mid s,\gamma).
$$

The design matrix must include pairs that vary length and family independently of quality, otherwise the coefficients are not identifiable.

## Agreement and its corrections

Raw agreement $p_o$ is misleading when labels are imbalanced. Cohen's kappa corrects for chance:

$$
\kappa = \frac{p_o - p_e}{1-p_e},\qquad p_e = \sum_k p_A(k)p_B(k).
$$

For more than two raters or missing labels use Krippendorff's alpha, which is defined through observed and expected disagreement across coincidence matrices. Both statistics equal 1 for perfect agreement and 0 at chance; negative values indicate systematic disagreement.

Inter-annotator agreement between *humans* sets the ceiling for a judge. If humans agree at $\kappa=0.55$, a judge reporting 95% agreement with one annotator is probably exploiting that annotator's idiosyncrasies rather than recovering truth.

## Confidence calibration

Ask the judge for a probability $c$ on each decision. Bin cases by $c$ and compute empirical accuracy $a_b$ in each bin. Expected calibration error is

$$
\mathrm{ECE} = \sum_b \frac{n_b}{N}\lvert a_b - c_b\rvert.
$$

A judge can be accurate but miscalibrated (confident when only 60% right), or calibrated but useless (always 50% confident). Report both accuracy and ECE. Fit isotonic regression or Platt scaling on a held-out calibration set to map raw scores to probabilities; never fit and evaluate on the same cases.

## Position bias in depth

For each pair, judge both orders. Define the swap-consistency rate

$$
\mathrm{SC} = \mathbb{1}[J(A,B)=A \land J(B,A)=B] + \mathbb{1}[J(A,B)=B \land J(B,A)=A].
$$

A perfectly position-biased judge has SC = 0 (it always picks the first position, so the two decisions are complementary in *position* but inconsistent in *content*). A content-driven judge has SC near 1. Position bias can be cancelled by order-averaging, but only if the underlying quality scores are stable; otherwise averaging hides noise rather than removing bias.

## Verbosity and self-preference

Estimate verbosity bias by regressing decisions on the length difference while controlling for human quality labels: a significant positive coefficient means the judge rewards length. Audit self-preference by showing identical content with superficial family markers removed or swapped; a shift indicates identity leakage. Practical mitigations: blind the judge to model identity, truncate to equal token budgets, and include a different model family in the judging panel.

## Worked example

200 pairs, human ground truth balanced. Judge agrees on 152 (76%). Always-A would agree on 50% (balanced labels), so $p_e=0.5$ and $\kappa=(0.76-0.5)/(1-0.5)=0.52$ — moderate. With position bias $\gamma_{pos}=0.4$, order-averaging raises agreement to 81% ($\kappa=0.62$). The same judge on a degenerate set where 90% of labels are A gives $p_e=0.82$, so 90% raw agreement yields $\kappa=(0.90-0.82)/0.18=0.44$ — far weaker than the raw number suggests.

## Implementation protocol

1. Freeze a human-labelled calibration set covering difficulty, length and model family.
2. Measure agreement, kappa, ECE, swap consistency and bias coefficients.
3. Revise the rubric; re-run the audit. Iterate until the instrument is stable.
4. Freeze the judge model, prompt and temperature; hash them.
5. Re-run the audit on every upgrade. A change that lowers kappa by more than a pre-set margin blocks release.

## Failure modes

Calibrating only on easy cases produces overconfidence on hard ones. Using the same model as generator and judge creates self-preference that no prompt can fully remove. Asking for a score without anchors gives scale compression near the middle. Judging a single order is the most common and most avoidable error.

## Experiment in this platform

Use the judge-bias visual simulator. Set all biases to zero and record agreement and swap consistency. Add position bias 0.4 and observe the swap rate collapse. Add verbosity bias and inspect the calibration bins. Your written explanation should state which statistic first revealed the bias and why.

## References

- Zheng et al., *Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena*, arXiv:2306.05685.
- Bavaresco et al., *LLMs instead of Human Judges? A Critical Survey* (2024).
- Guo et al., *On Calibration of Modern Neural Networks* (2017).
