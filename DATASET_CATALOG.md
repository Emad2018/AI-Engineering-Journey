# Dataset Catalog

Check each dataset's license and terms before redistributing it. Do not commit large or sensitive data.

| Dataset | Task | How to load | Suggested modules |
|---|---|---|---|
| Iris | Classification, clustering | `sklearn.datasets.load_iris` | ML fundamentals, clustering |
| Wine | Classification | `sklearn.datasets.load_wine` | Classification, PCA |
| Breast Cancer Wisconsin | Binary classification | `sklearn.datasets.load_breast_cancer` | Metrics, interpretability |
| Digits | Image classification | `sklearn.datasets.load_digits` | Dimensionality reduction |
| Diabetes | Regression | `sklearn.datasets.load_diabetes` | Regression |
| California Housing | Regression | `sklearn.datasets.fetch_california_housing` | Regression, feature engineering |
| 20 Newsgroups | Text classification | `sklearn.datasets.fetch_20newsgroups` | NLP |
| MNIST | Image classification | `torchvision.datasets.MNIST` | Neural networks, CNNs |
| CIFAR-10 | Image classification | `torchvision.datasets.CIFAR10` | CNNs, transfer learning |

## Adding a dataset

Record its name, task, source URL, license, size and the notebooks that use it.
