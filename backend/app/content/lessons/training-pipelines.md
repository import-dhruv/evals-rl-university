## Concept

An SFT pipeline loads data, tokenises, batches with padding, trains with checkpointing, and evaluates at intervals. Reliable pipelines make every stage resumable and deterministic.

## Mathematics

Set seeds for data order, dropout and initialisation. Use gradient accumulation to reach an effective batch size, and log learning rate, gradient norm and throughput. Save tokenizer and config with every checkpoint.

## Real-world engineering application

Pin data checksums and library versions. Run a tiny overfit test (train on 10 examples until loss approaches zero) to validate the pipeline before a full run.

## Implementation notes

```python
trainer.train(); trainer.save_model(out); tokenizer.save_pretrained(out)
```

## Failure analysis and debugging

Forgetting to set the seed for data shuffling. Saving weights without the tokenizer. Resuming with a different effective batch size and not adjusting the learning rate.

## References and further reading

Hugging Face Trainer docs; Accelerate docs.

## Experiment

Open the interactive visualisation attached to this lesson (type: `none`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
