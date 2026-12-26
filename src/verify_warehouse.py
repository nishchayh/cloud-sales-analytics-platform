from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parent.parent
WAREHOUSE = PROJECT_ROOT / "data" / "warehouse"

# Load warehouse tables
fact = pd.read_csv(WAREHOUSE / "fact_sales.csv")

dimensions = {
    "customer": pd.read_csv(WAREHOUSE / "dim_customer.csv"),
    "product": pd.read_csv(WAREHOUSE / "dim_product.csv"),
    "geography": pd.read_csv(WAREHOUSE / "dim_geography.csv"),
    "ship_mode": pd.read_csv(WAREHOUSE / "dim_ship_mode.csv"),
    "date": pd.read_csv(WAREHOUSE / "dim_date.csv"),
}

print("WAREHOUSE VALIDATION")
print("-" * 40)

# 1. Fact table checks
print("Fact rows:", len(fact))
print("Unique row IDs:", fact["row_id"].nunique())
print("Duplicate row IDs:", fact["row_id"].duplicated().sum())

# 2. Dimension primary-key checks
for name, dim in dimensions.items():
    key = f"{name}_key"
    print(f"\n{name.upper()} dimension:")
    print("Rows:", len(dim))
    print("Unique keys:", dim[key].nunique())
    print("Duplicate keys:", dim[key].duplicated().sum())

# 3. Foreign-key checks
foreign_keys = {
    "customer_key": "customer",
    "product_key": "product",
    "geography_key": "geography",
    "ship_mode_key": "ship_mode",
    "order_date_key": "date",
    "ship_date_key": "date",
}

print("\nFOREIGN KEY VALIDATION")
print("-" * 40)

for fact_column, dimension_name in foreign_keys.items():
    dimension_key = f"{dimension_name}_key"

    valid_keys = set(dimensions[dimension_name][dimension_key])
    missing = fact[fact_column].isna().sum()
    orphaned = (~fact[fact_column].isin(valid_keys)).sum()

    print(
        f"{fact_column}: "
        f"missing={missing}, "
        f"orphaned={orphaned}"
    )

print("\nValidation checks completed.")

