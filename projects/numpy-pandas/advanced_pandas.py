import pandas as pd
import numpy as np

import pandas as pd
import numpy as np

# Create a 2-level MultiIndex (region, quarter)
index = pd.MultiIndex.from_product(
    [["EU", "US"], ["Q1", "Q2", "Q3"]], names=["region", "quarter"]
)

df_multi = pd.DataFrame(
    {
        "revenue": [120_000, 135_000, 150_000, 200_000, 215_000, 240_000],
        "cost": [80_000, 85_000, 90_000, 130_000, 138_000, 145_000],
    },
    index=index,
)
print(df_multi.head())
# Cross-section: select 'Q2' across all regions (level="quarter")
q2_cross_section = df_multi.xs("Q2", level="quarter")
print("Q2 across all regions:\n", q2_cross_section)

raw_sales = pd.DataFrame(
    {
        "store": ["Berlin", "Munich", "Cairo", "Alexandria", "Berlin", "Cairo"],
        "category": [
            "Hardware",
            "Software",
            "Hardware",
            "Hardware",
            "Software",
            "Software",
        ],
        "units": [15, 40, 8, 25, 30, 50],
        "unit_price": [200.0, 120.0, 200.0, 200.0, 120.0, 120.0],
        "discount": [0.10, 0.05, 0.00, 0.15, 0.10, 0.20],
    }
)


# Scale up to 100,000 rows to make memory savings clear
large_df = pd.concat([raw_sales] * 16_667, ignore_index=True)

mem_before = large_df.memory_usage(deep=True).sum()

large_df["store"] = large_df["store"].astype("category")
large_df["category"] = large_df["category"].astype("category")

mem_after = large_df.memory_usage(deep=True).sum()

print(f"Memory before: {mem_before / 1024:.1f} KB")
print(f"Memory after:  {mem_after / 1024:.1f} KB")
print(f"Saved:         {(1 - mem_after / mem_before) * 100:.1f}%")

import time

perf_df = pd.DataFrame(
    {
        "units": np.random.randint(1, 100, size=200_000),
        "unit_price": np.random.uniform(10.0, 500.0, size=200_000),
        "discount": np.random.uniform(0.0, 0.3, size=200_000),
    }
)

# 1. Slow Python loop
t0 = time.perf_counter()
loop_totals = []
for _, row in perf_df.iterrows():
    loop_totals.append(row["units"] * row["unit_price"] * (1 - row["discount"]))
perf_df["loop_total"] = loop_totals
loop_time = time.perf_counter() - t0

# 2. Fast vectorized operation
t0 = time.perf_counter()
perf_df["vec_total"] = (
    perf_df["units"] * perf_df["unit_price"] * (1 - perf_df["discount"])
)
vec_time = time.perf_counter() - t0

print(f"Loop time:       {loop_time:.4f} s")
print(f"Vectorized time: {vec_time:.6f} s")
print(f"Speedup:         {loop_time / vec_time:,.0f}x faster")


def convert_categoricals(df: pd.DataFrame, cols: list[str]) -> pd.DataFrame:
    return df.assign(**{col: df[col].astype("category") for col in cols})


def log_memory(df: pd.DataFrame, label: str) -> pd.DataFrame:
    total_kb = df.memory_usage(deep=True).sum() / 1024
    print(f"[{label}] Memory usage: {total_kb:.2f} KB")
    return df


# Build a 60,000-row dataset from raw_sales
exercise_df = pd.concat([raw_sales] * 10_000, ignore_index=True)

summary_pipeline = (
    exercise_df.pipe(log_memory, label="Before categorical conversion")
    .pipe(convert_categoricals, cols=["store", "category"])
    .pipe(log_memory, label="After categorical conversion")
    .eval("net_revenue = units * unit_price * (1 - discount)")
    .query("units >= 15")
    .groupby(["store", "category"], observed=True, as_index=False)
    .agg(total_units=("units", "sum"), total_net_revenue=("net_revenue", "sum"))
    .sort_values("total_net_revenue", ascending=False)
)

print("\nRefactored Pipeline Output:\n", summary_pipeline)
