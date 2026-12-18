import pandas as pd
import numpy as np
from sklearn.datasets import load_iris
import seaborn as sns

# requirements 7: Pandas for Data Analysis
X, y = load_iris(return_X_y=True, as_frame=True)
# Or get a single DataFrame containing both features and target:
df = load_iris(as_frame=True).frame
print("Iris DataFrame head:\n", df.head())

# print the summary statistics of the data frame
summary_stats = df.describe()
print("Summary statistics of the DataFrame:\n", summary_stats)

# print the correlation matrix of the data frame
correlation_matrix = df.corr()
print("Correlation matrix of the DataFrame:\n", correlation_matrix)

# create a pivot table to summarize the data
pivot_table = df.pivot_table(
    values="sepal length (cm)",
    index="target",
    columns="sepal width (cm)",
    aggfunc="mean",
)
print("Pivot table of the DataFrame:\n", pivot_table)

# create a crosstab to show the frequency of target by sepal width
crosstab = pd.crosstab(df["target"], df["sepal width (cm)"])
print("Crosstab of target by sepal width:\n", crosstab)

# apply a function to each row of the data frame to create a new column
df["sepal_length_squared"] = df.apply(lambda row: row["sepal length (cm)"] ** 2, axis=1)
print("DataFrame with new column sepal_length_squared:\n", df)

# import timeseries data and perform time series analysis
flights = sns.load_dataset("flights")

flights["date"] = pd.to_datetime(
    flights["year"].astype(str) + "-" + flights["month"].astype(str) + "-01"
)
# resample the data to monthly frequency and calculate the mean number of passengers
monthly_passengers = flights.resample("ME", on="date")["passengers"].mean()
print("Monthly mean number of passengers:\n", monthly_passengers)


df.plot(x="sepal length (cm)", y="sepal width (cm)", kind="scatter")
