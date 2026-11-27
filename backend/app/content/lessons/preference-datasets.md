## Concept

A preference dataset stores comparisons with enough metadata to audit them: prompt, candidates, choice, rater, order, and collection policy. It is the training set for reward models and DPO.

## Mathematics

Data distribution determines what the optimised policy will learn. Cover the prompt distribution of deployment, include hard negatives near the decision boundary, and report label agreement.

## Real-world engineering application

Version the dataset and keep raw and filtered variants. Hold out a test split by prompt, not by comparison, to avoid leakage between similar prompts.

## Implementation notes

```python
train, test = split_by_prompt(pairs, seed=0)
```

## Failure analysis and debugging

Splitting comparisons from the same prompt across train and test. Oversampling easy pairs. Dropping disagreement labels that carry useful uncertainty information.

## References and further reading

Ouyang et al. arXiv:2203.02155; Rafailov et al. arXiv:2305.18290.

## Experiment

Open the interactive visualisation attached to this lesson (type: `preference_curve`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
