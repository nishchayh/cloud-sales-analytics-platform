
from pathlib import Path
import pandas as pd

# --------------------------------------------------
# 1. PROJECT PATHS
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parent.parent

RAW_PATH = PROJECT_ROOT / "data" / "raw" / "Global_Superstore.csv"
PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

# --------------------------------------------------
# 2. EXTRACT RAW DATA
# --------------------------------------------------

df = pd.read_csv(
    RAW_PATH,
    encoding="latin1",
    dtype={"Postal Code": "string"}
)

print("Raw dataset loaded:", len(df), "records")

# --------------------------------------------------
# 3. DATA TYPE TRANSFORMATION
# --------------------------------------------------

date_columns = ["Order Date", "Ship Date"]

for col in date_columns:
    df[col] = pd.to_datetime(
        df[col],
        errors="coerce"
    )

numeric_columns = [
    "Sales",
    "Quantity",
    "Discount",
    "Profit",
    "Shipping Cost"
]

for col in numeric_columns:
    df[col] = pd.to_numeric(
        df[col],
        errors="coerce"
    )

# --------------------------------------------------
# 4. DATA QUALITY VALIDATION
# --------------------------------------------------

rejection_reasons = pd.Series(
    "",
    index=df.index,
    dtype="string"
)

def add_rejection(condition, reason):
    global rejection_reasons

    rejection_reasons.loc[condition] = (
        rejection_reasons.loc[condition]
        .apply(
            lambda existing: (
                existing + "; " if existing else ""
            ) + reason
        )
    )

# Required field validation

add_rejection(
    df["Order ID"].isna() |
    df["Order ID"].astype("string").str.strip().eq(""),
    "Missing Order ID"
)

add_rejection(
    df["Sales"].isna(),
    "Missing or invalid Sales"
)

add_rejection(
    df["Order Date"].isna(),
    "Invalid Order Date"
)

add_rejection(
    df["Ship Date"].isna(),
    "Invalid Ship Date"
)

# Numerical validation

add_rejection(
    df["Quantity"].isna() |
    (df["Quantity"] <= 0),
    "Invalid Quantity"
)

add_rejection(
    df["Discount"].isna() |
    (df["Discount"] < 0) |
    (df["Discount"] > 1),
    "Invalid Discount"
)

# Date consistency validation

add_rejection(
    df["Order Date"].notna() &
    df["Ship Date"].notna() &
    (df["Ship Date"] < df["Order Date"]),
    "Ship Date before Order Date"
)

# --------------------------------------------------
# 5. SEPARATE VALID AND REJECTED RECORDS
# --------------------------------------------------

rejected_mask = rejection_reasons.ne("")

valid_df = df.loc[~rejected_mask].copy()
rejected_df = df.loc[rejected_mask].copy()

rejected_df["Rejection_Reason"] = (
    rejection_reasons.loc[rejected_mask]
)

# --------------------------------------------------
# 6. IDENTIFY BUSINESS EXCEPTIONS
# --------------------------------------------------

business_exceptions = valid_df[
    valid_df["Profit"] < 0
].copy()

# --------------------------------------------------
# 7. EXPORT PROCESSED DATA
# --------------------------------------------------

valid_df.to_csv(
    PROCESSED_DIR / "valid_records.csv",
    index=False
)

rejected_df.to_csv(
    PROCESSED_DIR / "rejected_records.csv",
    index=False
)

business_exceptions.to_csv(
    PROCESSED_DIR / "business_exceptions.csv",
    index=False
)

# --------------------------------------------------
# 8. VALIDATION SUMMARY
# --------------------------------------------------

print("\n========== VALIDATION REPORT ==========")

print("Total input records:", len(df))
print("Valid records:", len(valid_df))
print("Rejected records:", len(rejected_df))
print("Business exceptions:", len(business_exceptions))

print("\nOutput files saved to:", PROCESSED_DIR)

print("\nValidation completed successfully!")




