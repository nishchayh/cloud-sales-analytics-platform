
from pathlib import Path
import pandas as pd

# ------------------------------------------
# 1. PROJECT PATHS
# ------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parent.parent

INPUT_PATH = (
    PROJECT_ROOT / "data" / "processed" / "valid_records.csv"
)

OUTPUT_PATH = (
    PROJECT_ROOT / "data" / "processed" / "transformed_sales.csv"
)

# ------------------------------------------
# 2. EXTRACT VALIDATED DATA
# ------------------------------------------

df = pd.read_csv(
    INPUT_PATH,
    dtype={"Postal Code": "string"}
)

print("Input records:", len(df))

# ------------------------------------------
# 3. STANDARDIZE COLUMN NAMES
# ------------------------------------------

df.columns = (
    df.columns
    .str.strip()
    .str.lower()
    .str.replace(" ", "_", regex=False)
    .str.replace("-", "_", regex=False)
)

# ------------------------------------------
# 4. DATA TYPE TRANSFORMATION
# ------------------------------------------

df["order_date"] = pd.to_datetime(
    df["order_date"],
    errors="coerce"
)

df["ship_date"] = pd.to_datetime(
    df["ship_date"],
    errors="coerce"
)

df["postal_code"] = df["postal_code"].astype("string")

# ------------------------------------------
# 5. CREATE DATE ATTRIBUTES
# ------------------------------------------

df["order_year"] = df["order_date"].dt.year

df["order_month"] = df["order_date"].dt.month

df["order_month_name"] = (
    df["order_date"].dt.month_name()
)

df["shipping_days"] = (
    df["ship_date"] - df["order_date"]
).dt.days

# ------------------------------------------
# 6. CALCULATE PROFIT MARGIN
# ------------------------------------------

df["profit_margin"] = (
    df["profit"] / df["sales"]
) * 100

# ------------------------------------------
# 7. SORT RECORDS
# ------------------------------------------

df = df.sort_values(
    by=["order_date", "order_id"]
).reset_index(drop=True)

# ------------------------------------------
# 8. EXPORT TRANSFORMED DATA
# ------------------------------------------

df.to_csv(
    OUTPUT_PATH,
    index=False
)

# ------------------------------------------
# 9. SUMMARY
# ------------------------------------------

print("\nTransformation completed!")

print("Output records:", len(df))

print("Output columns:", len(df.columns))

print("Output saved to:", OUTPUT_PATH)

print("\nSample transformed data:")

print(
    df[
        [
            "order_id",
            "order_date",
            "category",
            "sales",
            "profit",
            "profit_margin",
            "shipping_days"
        ]
    ].head()
)

