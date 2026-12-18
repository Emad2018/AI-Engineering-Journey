import pandas as pd
import numpy as np

# requirements 5: Introduction to Pandas
# Pandas is a powerful library for data manipulation and analysis in Python. It provides data structures like Series and DataFrame that make it easy to work with structured data.

data_dictoflist = {
    "name": ["Alice", "Bob", "Charlie", "David", "Eva"],
    "age": [25, 30, 35, 40, 45],
    "score": [85.5, 90.0, 78.5, 92.0, 88.5],
}
data_listofdict = [
    {"name": "Alice", "age": 25, "score": 85.5},
    {"name": "Bob", "age": 30, "score": 90.0},
    {"name": "Charlie", "age": 35, "score": 78.5},
    {"name": "David", "age": 40, "score": 92.0},
    {"name": "Eva", "age": 45, "score": 88.5},
]
data_numpy = np.array(
    [
        ["Alice", 25, 85.5],
        ["Bob", 30, 90.0],
        ["Charlie", 35, 78.5],
        ["David", 40, 92.0],
        ["Eva", 45, 88.5],
    ]
)

series = pd.Series(data_dictoflist["age"], index=data_dictoflist["name"])

first = series.iloc[0]
second = series["Bob"]  # Accessing by index label

print("First:", first)
print("Second:", second)

df_dictoflist = pd.DataFrame(data_dictoflist)
df_listofdict = pd.DataFrame(data_listofdict)
df_numpy = pd.DataFrame(data_numpy, columns=["name", "age", "score"])
csvdata = df_dictoflist.to_csv("data/data.csv", index=False)
df = pd.read_csv("data/data.csv")
print("DataFrame head from CSV:\n", df.head())
print("DataFrame tail:\n", df.tail())

print("DataFrame info:\n", df.info())
print("DataFrame describe:\n", df.describe())
print("DataFrame shape:", df.shape)
print("DataFrame columns:", df.loc[:, ["name", "score"]])  # Selecting specific columns

isnan = df.isna()
cleaned_df = df.dropna()  # Dropping rows with NaN values
print("DataFrame after cleaning:\n", cleaned_df)
