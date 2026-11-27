## Concept

When outputs are open-ended, exact match is too brittle. **LLM-as-a-Judge** uses a language model to score or compare outputs against a rubric. It scales human-like judgement, but it is a *measurement instrument* with known biases that must be calibrated.

Three prompting styles:

- **Pointwise:** score a single response, usually 1–5 or 1–10, against a rubric.
- **Pairwise:** present responses A and B and ask which is better; produces preference rates.
- **Reference-based:** provide a gold answer and ask whether the candidate matches it semantically.

Reference-free evaluation is cheap but noisier; reference-based evaluation is more reliable but requires gold data and can punish valid alternative answers.

## Mathematics

For pairwise judging, model the judge's decision as a Bradley–Terry comparison with a bias term:

$$
P(A \succ B) = \sigma\big(s_A - s_B + \underbrace{\gamma_{pos}}_{\text{position}} + \underbrace{\gamma_{len}(l_A - l_B)}_{\text{verbosity}} + \underbrace{\gamma_{self} \mathbb{1}[A \in \text{own family}]}_{\text{self-preference}}\big).
$$

Calibration is agreement between judge and human labels, preferably chance-corrected:

$$
\kappa = \frac{p_o - p_e}{1 - p_e},
$$

where $p_o$ is observed agreement and $p_e$ expected chance agreement. A judge with 80% agreement on a task where always answering "A" gets 75% is barely useful.

## Interactive visual

The bias simulator lets you dial position bias, verbosity bias, and self-preference, then plots judge agreement against ground truth and the rate of position-swap inconsistencies. A calibrated judge has high agreement **and** high swap consistency (judging A/B and B/A should flip the decision).

## Engineering application

Production rubrics should be specific ("does the answer cite the exact error code?"), not global ("is this good?"). Sample a human-labelled subset, compute agreement and Cohen's kappa, and re-run that calibration whenever the judge model, prompt, or temperature changes. Randomise A/B order and average both orders to cancel position bias.

## Code

```python
def pairwise_agreement(judge, pairs, ground_truth):
    decisions = [judge(a, b) for a, b in pairs]
    return sum(d == g for d, g in zip(decisions, ground_truth)) / len(pairs)
```

## Experiment

Run the bias simulator with all biases at zero, then with position bias 0.4. Record the drop in agreement and the drop in swap consistency. This is a real computation with a stored seed — not a canned chart.

## Failure modes

- **Position bias:** preferring the first answer regardless of content.
- **Verbosity bias:** equating length with quality.
- **Self-preference:** preferring outputs from the same model family.
- **Judge contamination:** the judge has memorised the benchmark answer.
- **Rubric vagueness:** different criteria applied across examples.

## References

- Zheng et al., *Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena*, arXiv:2306.05685.
- Bavaresco et al., *LLMs instead of Human Judges?* (2024) — on bias and reliability.
