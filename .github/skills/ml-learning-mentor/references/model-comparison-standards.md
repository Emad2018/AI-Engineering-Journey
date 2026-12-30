# Model Comparison Standards

Whenever several models apply, compare all of:

| Criterion | Question |
|---|---|
| Mathematical foundations | What is being modelled or optimized? |
| Core concept | What is the central idea? |
| Core algorithm | How does it work and how is it fitted? |
| Performance and metrics | Which metrics matter, and what did experiments show? |
| When to use / avoid | Which situations favour or rule it out? |
| Advantages | Where does it excel? |
| Limitations | Where does it fail? |
| Assumptions | What must hold for the data? |
| Hyperparameters | Which matter most? |
| Computational complexity | Training and prediction cost? |
| Interpretability | Can a prediction be explained? |
| Scalability | How does it behave with more rows and features? |
| Data requirements | How much data and preprocessing? |
| Real-world use cases | Where is it used? |

## Experiments

- Where appropriate, use the same dataset, splits, preprocessing effort and tuning budget.
- Fit preprocessing on training data only. Keep the test set untouched until the end.
- Report mean and spread across folds or seeds.
- Start with a simple baseline.

## Charts and metrics

As applicable: accuracy, precision, recall, F1-score, ROC-AUC, training time, prediction time, learning curves and confusion matrices. For regression use MAE, RMSE and R².

**Never invent experimental results.** Leave a TODO until the code has been run.
