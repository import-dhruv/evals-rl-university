## Concept

Tokenizers split text into subword units. Because models see tokens, not characters, tokenisation affects loss, context length and apparent behaviour.

## Mathematics

Byte-pair encoding merges frequent pairs; a tokenizer has a vocabulary V and an encoding function enc(text)->ids. The same string with different leading whitespace can produce different token sequences.

## Real-world engineering application

Inspect tokenised examples before training. Ensure the chat template and special tokens match the base model. Count tokens for budget and evaluate on token-level truncation.

## Implementation notes

```python
ids = tokenizer(text, add_special_tokens=False)["input_ids"]
```

## Failure analysis and debugging

Assuming word count equals token count. Applying a different tokenizer than the model was trained with. Losing special tokens when formatting data.

## References and further reading

Hugging Face tokenizers documentation; SFT lesson in this platform.

## Experiment

Open the interactive visualisation attached to this lesson (type: `none`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
