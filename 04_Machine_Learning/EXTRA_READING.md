# Classical Machine Learning: Extra Reading

Short summaries of topics outside the core curriculum. No notebooks are planned for them.

## ML Fundamentals

- **What is Machine Learning**: Learn a function from data instead of coding rules.
- **ML Workflow**: Frame, collect, prepare, train, evaluate, deploy, monitor.
- **Loss Functions and Empirical Risk**: Training minimises average loss on the data.

## Supervised Learning

- **Supervised Learning Overview**: Learn from labelled examples.
- **Regression vs Classification**: Predict a quantity or a category.
- **Supervised Learning Model Comparison**: Start linear, then try tree ensembles for tabular data.

## Supervised Learning / Regression

- **Lasso Regression**: L1 penalty that can set coefficients to zero.
- **Elastic Net**: Mix of L1 and L2 penalties for correlated features.
- **Decision Tree Regression**: Piecewise constant predictions from splits.
- **Random Forest Regression**: Average of decorrelated trees.
- **Gradient Boosting Regression**: Trees added in sequence to fit the remaining error.
- **XGBoost Regression**: Regularised, fast gradient boosting.
- **LightGBM Regression**: Histogram-based, leaf-wise boosting for large data.
- **CatBoost Regression**: Boosting with built-in categorical handling.
- **SVR**: Fits within a margin of tolerance, optionally with kernels.
- **KNN Regression**: Average the targets of the nearest points.

## Supervised Learning / Classification

- **KNN Classification**: Vote among the nearest points.
- **Naive Bayes**: Bayes' theorem with independent features; strong text baseline.
- **SVM Classification**: Maximum-margin boundary, optionally with kernels.
- **Gradient Boosting Classification**: Sequential trees that reduce log loss.
- **LightGBM Classification**: Fast leaf-wise boosting for large data.
- **CatBoost Classification**: Boosting suited to many categorical features.
- **Neural Network Classification**: A multilayer perceptron with a softmax or sigmoid output.

## Supervised Learning / Ensemble Methods

- **Bagging**: Train on bootstrap samples and average to cut variance.
- **Boosting**: Add weak learners in sequence to cut bias.
- **Stacking**: A meta-model combines the predictions of others.
- **Voting Classifiers**: Majority or averaged-probability vote.

## Supervised Learning / Model Selection

- **Model Selection Criteria**: AIC, BIC and validation score weigh fit against complexity.
- **Learning and Validation Curves**: Diagnose underfitting and overfitting.

## Supervised Learning / Hyperparameter Tuning

- **Grid Search**: Try every combination in a small grid.
- **Random Search**: Sample combinations; often better than a grid for the same budget.
- **Bayesian Optimization**: A surrogate model picks the next trial.

## Unsupervised Learning

- **Unsupervised Learning Overview**: Find structure without labels.
- **Unsupervised Learning Model Comparison**: Pick by goal: group, compress or detect the unusual.

## Unsupervised Learning / Clustering

- **Hierarchical Clustering**: Merge or split clusters into a tree.
- **HDBSCAN**: Density clustering that copes with varying density.
- **Gaussian Mixture Models**: Soft clusters from a mix of Gaussians.

## Unsupervised Learning / Dimensionality Reduction

- **LDA**: Projection that best separates known classes.
- **t SNE**: Visualises local neighbourhoods; distances between clusters mislead.
- **UMAP**: Faster neighbourhood-preserving embedding.
- **Truncated SVD**: Dimensionality reduction that works on sparse data.
- **Dimensionality Reduction Comparison**: PCA for linear compression, UMAP or t-SNE for plots.

## Unsupervised Learning / Anomaly Detection

- **One Class SVM**: Learns a boundary around normal data.
- **Local Outlier Factor**: Flags points in sparser areas than their neighbours.
- **Anomaly Detection Comparison**: Start with statistics, then Isolation Forest.

## Unsupervised Learning / Association Rules

- **Apriori**: Finds frequent item sets level by level.
- **FP Growth**: Finds frequent item sets without generating candidates.
- **Support Confidence and Lift**: Measures of how useful an association rule is.

## Semi Supervised Learning

- **Semi Supervised Fundamentals**: Use unlabelled data alongside a few labels.
- **Self Training**: Retrain on confident pseudo-labels.
- **Label Propagation and Spreading**: Spread labels over a similarity graph.

## Reinforcement Learning

- **RL Fundamentals**: An agent learns actions from rewards.
- **Markov Decision Processes**: States, actions, transitions and rewards.
- **Multi Armed Bandits**: Balance exploring and exploiting.
- **Dynamic Programming**: Solve a known decision process iteratively.
- **Monte Carlo and TD Learning**: Estimate value from experience.
- **Q Learning and SARSA**: Off-policy and on-policy value learning.
- **Deep Q Networks**: A neural network approximates action values.
- **Policy Gradient and Actor Critic**: Optimise the policy directly, with a value critic.

## Feature Engineering

- **Feature Engineering for ML**: Shape inputs so the model can learn the pattern.
- **Filter Methods**: Rank features with statistics before modelling.
- **Wrapper and Embedded Selection**: Select features by model performance or during training.
- **Target Encoding**: Replace a category with its target average, out of fold.

## Model Evaluation

- **Probability Calibration**: Make predicted probabilities match observed frequencies.
- **Statistical Model Comparison**: Test whether a score difference exceeds noise.

## Model Interpretability

- **Interpretability Fundamentals**: Global versus local explanations.
- **Intrinsically Interpretable Models**: Linear models and small trees explain themselves.
- **Feature Importance**: Permutation importance is more reliable than impurity importance.
- **Partial Dependence and ICE**: How predictions change as one feature varies.

## Imbalanced Learning

- **Resampling and SMOTE**: Rebalance the training folds only.
- **Cost Sensitive Learning**: Penalise costly mistakes more.
- **Threshold Tuning**: Choose the decision cut-off from error costs.

## Time Series Machine Learning

- **Time Series Fundamentals**: Trend, seasonality, autocorrelation and stationarity.
- **ARIMA and SARIMA**: Classical models using past values and errors.
- **Exponential Smoothing**: Weighted averages that favour recent data.
- **Forecasting Model Comparison**: Always compare against a naive forecast.

## Explainable AI

- **XAI Fundamentals**: Why and when models need explanations.
- **LIME**: Local explanation from a simple surrogate model.
- **Counterfactual Explanations**: The smallest change that flips a prediction.
- **Fairness and Responsible AI**: Measure performance across groups and document limits.

[Back to Classical Machine Learning](README.md)
