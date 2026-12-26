
from pathlib import Path
import pandas as pd

# --------------------------------------------------
# 1. PROJECT PATHS
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parent.parent

INPUT_PATH = PROJECT_ROOT / "data" / "processed" / "transformed_sales.csv"
OUTPUT_DIR = PROJECT_ROOT / "data" / "warehouse"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# --------------------------------------------------
# 2. LOAD TRANSFORMED DATA
# --------------------------------------------------

df = pd.read_csv(
    INPUT_PATH,
    dtype={"postal_code": "string"},
    parse_dates=["order_date", "ship_date"]
)

print("Source records:", len(df))

# --------------------------------------------------
# 3. CREATE DIM_CUSTOMER
# --------------------------------------------------

customer_columns = [
    "customer_id",
    "customer_name",
    "segment"
]

dim_customer = (
    df[customer_columns]
    .drop_duplicates()
    .sort_values(customer_columns)
    .reset_index(drop=True)
)

dim_customer.insert(
    0,
    "customer_key",
    range(1, len(dim_customer) + 1)
)

# Check whether a customer ID has conflicting attributes
customer_conflicts = (
    dim_customer.groupby("customer_id")
    .agg(
        customer_names=("customer_name", "nunique"),
        segments=("segment", "nunique")
    )
)

customer_conflicts = customer_conflicts[
    (customer_conflicts["customer_names"] > 1) |
    (customer_conflicts["segments"] > 1)
]

print("Customer ID conflicts:", len(customer_conflicts))

# --------------------------------------------------
# 4. CREATE DIM_PRODUCT
# --------------------------------------------------

# Product ID alone is not unique in this dataset.
# Use all descriptive attributes to identify a product record.

product_columns = [
    "product_id",
    "product_name",
    "category",
    "sub_category"
]

dim_product = (
    df[product_columns]
    .drop_duplicates()
    .sort_values(product_columns)
    .reset_index(drop=True)
)

dim_product.insert(
    0,
    "product_key",
    range(1, len(dim_product) + 1)
)

print("Unique product records:", len(dim_product))

# --------------------------------------------------
# 5. CREATE DIM_GEOGRAPHY
# --------------------------------------------------

geo_columns = [
    "city",
    "state",
    "country",
    "postal_code",
    "market",
    "region"
]

dim_geography = (
    df[geo_columns]
    .drop_duplicates()
    .sort_values(geo_columns, na_position="last")
    .reset_index(drop=True)
)

dim_geography.insert(
    0,
    "geography_key",
    range(1, len(dim_geography) + 1)
)

# --------------------------------------------------
# 6. CREATE DIM_SHIP_MODE
# --------------------------------------------------

dim_ship_mode = (
    df[["ship_mode"]]
    .drop_duplicates()
    .sort_values("ship_mode")
    .reset_index(drop=True)
)

dim_ship_mode.insert(
    0,
    "ship_mode_key",
    range(1, len(dim_ship_mode) + 1)
)

# --------------------------------------------------
# 7. CREATE DIM_DATE
# --------------------------------------------------

all_dates = pd.concat(
    [df["order_date"], df["ship_date"]],
    ignore_index=True
).dropna().drop_duplicates().sort_values()

dim_date = pd.DataFrame({
    "full_date": all_dates
})

dim_date["date_key"] = (
    dim_date["full_date"].dt.strftime("%Y%m%d").astype("int64")
)

dim_date["year"] = dim_date["full_date"].dt.year
dim_date["quarter"] = dim_date["full_date"].dt.quarter
dim_date["month"] = dim_date["full_date"].dt.month
dim_date["month_name"] = dim_date["full_date"].dt.month_name()
dim_date["day"] = dim_date["full_date"].dt.day
dim_date["day_name"] = dim_date["full_date"].dt.day_name()

dim_date = dim_date[
    [
        "date_key",
        "full_date",
        "year",
        "quarter",
        "month",
        "month_name",
        "day",
        "day_name"
    ]
].reset_index(drop=True)

# --------------------------------------------------
# 8. CREATE LOOKUP MAPS
# --------------------------------------------------

customer_map = dim_customer.set_index(
    ["customer_id", "customer_name", "segment"]
)["customer_key"]

product_map = dim_product.set_index(
    product_columns
)["product_key"]

geo_map = dim_geography.set_index(
    geo_columns
)["geography_key"]

ship_mode_map = dim_ship_mode.set_index(
    "ship_mode"
)["ship_mode_key"]

date_map = dim_date.set_index(
    "full_date"
)["date_key"]

# --------------------------------------------------
# 9. BUILD FACT TABLE
# --------------------------------------------------

fact_sales = df[
    [
        "row_id",
        "order_id",
        "order_date",
        "ship_date",
        "customer_id",
        "customer_name",
        "segment",
        "product_id",
        "product_name",
        "category",
        "sub_category",
        "city",
        "state",
        "country",
        "postal_code",
        "market",
        "region",
        "ship_mode",
        "sales",
        "quantity",
        "discount",
        "profit",
        "shipping_cost",
        "profit_margin",
        "order_priority"
    ]
].copy()

fact_sales["customer_key"] = pd.MultiIndex.from_frame(
    fact_sales[["customer_id", "customer_name", "segment"]]
).map(customer_map)

fact_sales["product_key"] = pd.MultiIndex.from_frame(
    fact_sales[product_columns]
).map(product_map)

fact_sales["geography_key"] = pd.MultiIndex.from_frame(
    fact_sales[geo_columns]
).map(geo_map)

fact_sales["ship_mode_key"] = fact_sales["ship_mode"].map(
    ship_mode_map
)

fact_sales["order_date_key"] = fact_sales["order_date"].map(
    date_map
)

fact_sales["ship_date_key"] = fact_sales["ship_date"].map(
    date_map
)

# Keep the fact table focused on keys and measurable values
fact_sales = fact_sales[
    [
        "row_id",
        "order_id",
        "customer_key",
        "product_key",
        "geography_key",
        "ship_mode_key",
        "order_date_key",
        "ship_date_key",
        "sales",
        "quantity",
        "discount",
        "profit",
        "shipping_cost",
        "profit_margin",
        "order_priority"
    ]
]

# --------------------------------------------------
# 10. VALIDATE WAREHOUSE
# --------------------------------------------------

assert fact_sales["row_id"].is_unique, "Duplicate fact row IDs!"

assert fact_sales["product_key"].notna().all(), (
    "Some product records could not be mapped!"
)

assert fact_sales["customer_key"].notna().all(), (
    "Some customer records could not be mapped!"
)

assert fact_sales["geography_key"].notna().all(), (
    "Some geography records could not be mapped!"
)

assert fact_sales["ship_mode_key"].notna().all(), (
    "Some shipping modes could not be mapped!"
)

assert fact_sales["order_date_key"].notna().all(), (
    "Some order dates could not be mapped!"
)

assert fact_sales["ship_date_key"].notna().all(), (
    "Some shipping dates could not be mapped!"
)

assert len(fact_sales) == len(df), (
    "Fact table row count does not match source!"
)

# --------------------------------------------------
# 11. EXPORT WAREHOUSE TABLES
# --------------------------------------------------

tables = {
    "fact_sales": fact_sales,
    "dim_customer": dim_customer,
    "dim_product": dim_product,
    "dim_geography": dim_geography,
    "dim_ship_mode": dim_ship_mode,
    "dim_date": dim_date
}

for table_name, table_df in tables.items():
    output_path = OUTPUT_DIR / f"{table_name}.csv"
    table_df.to_csv(output_path, index=False)

    print(f"{table_name}: {len(table_df)} rows exported")

print("\nWarehouse creation completed successfully!")
print("Output directory:", OUTPUT_DIR)

