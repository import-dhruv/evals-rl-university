## Concept

The default fine-tuning objective is masked next-token cross-entropy on target responses. Variants include contrastive objectives, loss on completion only, and auxiliary regularisers to stay close to the base model.

## Mathematics

L_SFT = -sum_{t in target} log pi_theta(y_t | x, y_<t). Masking prompt tokens prevents the model from learning to reproduce instructions. Adding a KL-to-base term reduces drift.

## Real-world engineering application

Verify masking by computing the fraction of unmasked tokens. Log train and eval loss on the same distribution; a falling train loss with rising eval loss means overfitting.

## Implementation notes

```python
mask = target_mask; loss = -(log_probs * mask).sum()/mask.sum()
```

## Failure analysis and debugging

Training on prompt tokens. Using an unmasked padding token in the loss. Comparing losses across different sequence-length distributions.

## References and further reading

Hugging Face Trainer documentation.

## Experiment

Open the interactive visualisation attached to this lesson (type: `none`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
