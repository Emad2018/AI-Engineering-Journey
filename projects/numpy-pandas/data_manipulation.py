import pandas as pd
import seaborn as sns
import numpy as np

# requirements 6: Data Manipulation with Pandas
# get standard data from pandas library
df = sns.load_dataset("iris")
print("Iris DataFrame head:\n", df.head())

# selecting specific row based on condition
selected_rows = df[df["species"] == "setosa"]
print("Selected rows where species is setosa:\n", selected_rows)

# selcting 2 different species
selected_rows_multiple = df[
    (df["species"] == "setosa") | (df["species"] == "versicolor")
]
print("Selected rows where species is setosa or versicolor:\n", selected_rows_multiple)

# sorting data frame baed on a specific column
sorted_df = df.sort_values(by="sepal_length", ascending=False)
print("DataFrame sorted by sepal_length in descending order:\n", sorted_df)

# creating a new column based on existing columns
df["sepal_area"] = df["sepal_length"] * df["sepal_width"]
print("DataFrame with new column sepal_area:\n", df)

# rename the columns of the data frame
df.rename(
    columns={"sepal_length": "Sepal Length", "sepal_width": "Sepal Width"}, inplace=True
)
print("DataFrame with renamed columns:\n", df)

# dropping a column from the data frame
df.drop(columns=["petal_length"], inplace=True)
print("DataFrame after dropping petal_length column:\n", df)

# group by operation on the data frame
summary = df.groupby("species")["petal_width"].agg(["mean", "min", "max"])
print(summary.head())

# merging two data frames based on a common column
df1 = df[df["species"] == "setosa"]
df2 = df[df["species"] == "versicolor"]
merged_df = pd.merge(df1, df2, on="species", how="inner")
print("Merged DataFrame:\n", merged_df)

# exercise: import sales data amd filter on sales > 500

# creat a dummy 1000 sales data frame with random values for product, sales, and region
sales_data = {
    "product": np.random.choice(
        ["Product A", "Product B", "Product C", "Product D"], size=1000
    ),
    "sales": np.random.randint(100, 1000, size=1000),
    "region": np.random.choice(["North", "South", "East", "West"], size=1000),
}
sales_df = pd.DataFrame(sales_data)
filtered_sales_df = sales_df[sales_df["sales"] > 500]
print("Filtered Sales DataFrame:\n", filtered_sales_df)

# compute total and average sales per region, and merge with a regions-info DataFrame.
region_summary = filtered_sales_df.groupby("region").agg({"sales": ["sum", "mean"]})
print("Region-wise sales summary:\n", region_summary)
