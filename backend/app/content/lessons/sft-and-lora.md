## Concept

Post-training turns a base language model — trained to predict the next token — into an assistant that follows instructions. Stage one is **supervised fine-tuning (SFT)**: collect prompt–response pairs, mask the prompt tokens, and minimise the negative log-likelihood of the response tokens.

$$
L_{SFT}(\theta) = -\sum_{t=1}^{T} \log \pi_\theta(y_t \mid x, y_{<t}).
$$

Full fine-tuning updates every parameter and is expensive. **LoRA** freezes the base weights $W_0$ and learns a low-rank update:

$$
W = W_0 + \frac{\alpha}{r}BA, \quad B\in\mathbb{R}^{d\times r},\ A\in\mathbb{R}^{r\times k},\ r \ll d.
$$

**QLoRA** keeps the frozen base in 4-bit quantised form and trains LoRA adapters in higher precision, cutting memory dramatically.

## Mathematics

The number of trainable parameters drops from $d\times k$ to $r(d+k)$. For $d=k=4096$ and $r=16$, that is ~131k instead of 16.7M — a 128× reduction per matrix.

**Tokenisation pitfalls:** the loss is over tokens, not characters. Adding a leading space or changing punctuation can change token boundaries and therefore the learning signal. Always inspect tokenised examples before training.

## Interactive visual

An RLHF data-flow figure (rendered on the lesson page) shows: base model → SFT → preference data → reward model → policy optimisation → evaluation.

## Engineering application

A good SFT dataset is diverse, deduplicated, and has consistent formatting. Evaluate after SFT with a held-out set and a benchmark suite *before* touching preference optimisation — many apparent "RLHF gains" are really SFT data improvements.

## Code

```python
# Mask prompt tokens so loss is computed only on the answer.
labels = [-100] * len(prompt_ids) + answer_ids
```

## Experiment

Full transformer fine-tuning requires a GPU worker and is **planned** in this build. The executable part today is the evaluation of SFT-style outputs: run a benchmark on candidate responses and inspect per-case scores.

## Failure modes

- Training on prompt tokens wastes capacity and teaches the model to echo instructions.
- Distribution mismatch between SFT prompts and real user traffic.
- Overfitting a small instruction set, causing loss of general capability.

## References

- Ouyang et al., *Training language models to follow instructions with human feedback*, arXiv:2203.02155.
- Hu et al., *LoRA: Low-Rank Adaptation of Large Language Models*, arXiv:2106.09685.
- Dettmers et al., *QLoRA*, arXiv:2305.14314.
