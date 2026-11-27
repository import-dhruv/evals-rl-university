## Concept

A confusion matrix tabulates true label against predicted label. It exposes which errors a model makes, information that scalar accuracy destroys. Rows are actual classes and columns are predicted classes.

## Mathematics

For classes c_1..c_k, entry M_ij counts items with true class i predicted as j. Precision for class j is M_jj / sum_i M_ij; recall is M_jj / sum_j M_ij. Cohen's kappa corrects accuracy for chance agreement.

## Real-world engineering application

Always print the matrix alongside aggregate metrics for classification evals. Normalise by row to see per-class recall patterns, and inspect the largest off-diagonal cells first.

## Implementation notes

```python
cm = [[1, 4], [0, 95]]  # many negatives misclassified as positives
```

## Failure analysis and debugging

Transposing rows and columns. Ignoring class imbalance so the diagonal looks impressive while rare classes fail. Treating a matrix from one seed as definitive.

## References and further reading

Powers (2011), *Evaluation: From Precision, Recall and F-Measure to ROC...*; scikit-learn metrics docs.

## Experiment

Open the interactive visualisation attached to this lesson (type: `confusion_matrix`) and change one parameter at a time. Run the seeded experiment in the lab, record the metrics, and explain the result in your own words before claiming proficiency.
