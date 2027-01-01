# Model Comparison Standards

## Where comparisons live

- **One comparison notebook per folder** that holds alternative models for the same task. It is the only place those models are compared.
- Reuse the folder's existing comparison notebook (for example `03_Supervised_Learning_Model_Comparison.ipynb`). Otherwise create `NN_<Folder>_Model_Comparison.ipynb` with the next free number, such as `13_Regression_Model_Comparison.ipynb`.
- A parent folder's comparison notebook compares model families and links to the subfolder comparisons without repeating their tables.
- Folders without alternative models get none. A topic *about* comparing (such as `05_Statistical_Model_Comparison.ipynb`) is an ordinary topic notebook.
- In other notebooks, a trivial baseline (mean, majority class) and a from-scratch versus library check of the same model are allowed.

## Criteria

One table, models as columns:

core idea and objective · assumptions · key hyperparameters · training and prediction cost · interpretability · scalability · data and preprocessing needs · strengths · weaknesses · use when / avoid when

## Experiments

- Same data, splits, preprocessing effort and tuning budget for every model.
- Fit preprocessing on training data only. Keep the test set untouched until the end.
- Start with a simple baseline. Report mean and spread across folds or seeds.
- Metrics as applicable: accuracy, precision, recall, F1, ROC-AUC (classification); MAE, RMSE, R² (regression); training and prediction time.
- Run the models one after another.
- **Never invent results.** Leave a `TODO` until the code has run.

## Conclusion

End with a decision guide: given the data and constraints, which model to try first and why.
