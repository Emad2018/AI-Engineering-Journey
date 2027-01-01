# Data Analysis: Extra Reading

Short summaries of topics outside the core curriculum. No notebooks are planned for them.

## NumPy

- **NumPy Arrays**: Typed, contiguous, multi-dimensional memory.
- **Indexing and Slicing**: Slices are views; fancy indexing copies.
- **NumPy Linear Algebra**: `@`, `solve` and decompositions in `numpy.linalg`.
- **Random Number Generation**: Use `default_rng(seed)` for reproducibility.

## Pandas

- **Series and DataFrames**: Labelled one and two dimensional data.
- **Data Loading and IO**: Read CSV, Parquet and SQL with explicit types.
- **Pandas Time Series**: Date indexes, resampling and rolling windows.
- **Pandas Performance**: Vectorise, choose dtypes and read in chunks.

## Data Cleaning

- **Duplicates and Inconsistencies**: Normalise values before removing duplicates.
- **Data Type Conversion**: Convert explicitly and check what failed to parse.
- **Outlier Treatment**: Investigate first, then cap, transform or remove.
- **Text Cleaning**: Normalise case, spacing and encoding.

## Exploratory Data Analysis

- **Univariate Analysis**: One variable's distribution.
- **Bivariate Analysis**: Relationships between two variables.
- **Multivariate Analysis**: Interactions among several variables.
- **Automated EDA Tools**: Quick profile reports that still need interpretation.

## Data Visualization

- **Visualization Principles**: One question per chart, honest axes, clear labels.
- **Matplotlib**: The base plotting library, with figures and axes.
- **Seaborn**: Statistical charts on top of Matplotlib.
- **Plotly Interactive Charts**: Zoomable, hoverable charts.
- **Geospatial Visualization**: Maps of point and region data.
- **Dashboards**: Live views of key metrics.

## Feature Engineering

- **Feature Creation**: Derive informative columns from raw ones.
- **Date Time and Text Features**: Calendar parts, cycles and text counts.
- **Aggregation Features**: Per-group statistics, computed without leakage.

## Data Preprocessing

- **Scaling and Normalization**: Fit on training data only; distance-based models need it.
- **Categorical Encoding**: One-hot, ordinal and target encoding.
- **Data Transformations**: Log and power transforms to reduce skew.

## SQL for Data Analysis

- **SQL Fundamentals**: Select, filter and sort relational data.
- **Filtering and Aggregation**: `WHERE` filters rows, `HAVING` filters groups.
- **Subqueries and CTEs**: Break a query into named steps.
- **SQL with Python**: Use parameterised queries to prevent injection.

## Statistical Analysis

- **Distribution Analysis**: Check shape and fit before choosing a method.
- **Correlation and Association Analysis**: Correlation does not show cause.
- **Group Comparison Analysis**: Choose a test and report the effect size.
- **Trend and Seasonality Analysis**: Decompose a series into trend, season and residual.

## Data Storytelling

- **Storytelling Fundamentals**: Context, finding, then action.
- **Choosing the Right Chart**: Match the chart to comparison, trend or distribution.
- **Communicating Insights**: Lead with the decision the data supports.

[Back to Data Analysis](README.md)
