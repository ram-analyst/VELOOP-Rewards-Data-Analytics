
from pathlib import Path
import pandas as pd

# Locate the project folder
PROJECT_FOLDER = Path(__file__).resolve().parent.parent

# Original Excel workbook
FILE_PATH = (
    PROJECT_FOLDER
    / "Data"
    / "Raw_Data"
    / "VELoop_Rewards_Data_01.xlsx"
)

# Read the messy user dataset
df = pd.read_excel(
    FILE_PATH,
    sheet_name="Users_Messy_Audit"
)

print("=" * 65)
print("MESSY USER DATA AUDIT INVESTIGATION")
print("=" * 65)

# 1. Dataset information
print("\n1. DATASET INFORMATION")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])

# 2. Missing values
print("\n2. MISSING VALUES BY COLUMN")
missing = df.isnull().sum()
missing = missing[missing > 0].sort_values(ascending=False)

print(missing)

# 3. Total missing cells
print("\n3. TOTAL MISSING CELLS")
print("Total:", df.isnull().sum().sum())

# 4. Duplicate rows
print("\n4. DUPLICATE ROW INVESTIGATION")
duplicate_count = df.duplicated().sum()

print("Exact duplicate rows:", duplicate_count)
print("Rows after removing exact duplicates:", len(df) - duplicate_count)

# 5. Duplicate user IDs
print("\n5. DUPLICATE USER ID INVESTIGATION")

if "user_id" in df.columns:
    duplicate_ids = df[
        df["user_id"].duplicated(keep=False)
    ].sort_values("user_id")

    print("Rows with repeated user IDs:", len(duplicate_ids))

    if not duplicate_ids.empty:
        print("\nRepeated user ID records:")
        print(duplicate_ids.to_string(index=False))
    else:
        print("No repeated user IDs found.")

# 6. Display records with missing values
print("\n6. SAMPLE RECORDS WITH MISSING VALUES")

missing_records = df[df.isnull().any(axis=1)]

print("Records containing missing values:", len(missing_records))
print("\nFirst 10 records:")
print(missing_records.head(10).to_string(index=False))

# 7. Final message
print("\n" + "=" * 65)
print("INVESTIGATION COMPLETED")
print("Original Excel workbook was not modified.")
print("=" * 65)
