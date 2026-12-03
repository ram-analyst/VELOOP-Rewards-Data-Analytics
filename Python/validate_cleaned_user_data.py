
from pathlib import Path
import pandas as pd

# Locate the project folder
project_folder = Path(__file__).resolve().parent.parent

# Cleaned user dataset
input_file = (
    project_folder
    / "Data"
    / "Cleaned_Data"
    / "VELOOP_Users_Cleaned.xlsx"
)

print("=" * 60)
print("VELOOP CLEANED USER DATA VALIDATION")
print("=" * 60)

# Load cleaned data
df = pd.read_excel(input_file, sheet_name="Users_Cleaned")

# Basic information
print("\n1. DATASET INFORMATION")
print("-" * 60)
print(f"Total rows: {len(df)}")
print(f"Total columns: {len(df.columns)}")
print(f"Total cells: {df.shape[0] * df.shape[1]}")

# Check duplicate records
print("\n2. DUPLICATE CHECK")
print("-" * 60)
print(f"Exact duplicate rows: {df.duplicated().sum()}")
print(f"Duplicate user IDs: {df['user_id'].duplicated().sum()}")
print(f"Unique user IDs: {df['user_id'].nunique()}")

# Check missing values
print("\n3. MISSING VALUE CHECK")
print("-" * 60)
missing_values = df.isnull().sum()

for column, count in missing_values.items():
    if count > 0:
        print(f"{column}: {count}")

print(f"\nTotal missing cells: {int(missing_values.sum())}")

# Check data types
print("\n4. COLUMN DATA TYPES")
print("-" * 60)
for column, data_type in df.dtypes.items():
    print(f"{column}: {data_type}")

# Check user ID validity
print("\n5. USER ID VALIDATION")
print("-" * 60)
print(f"Missing user IDs: {df['user_id'].isnull().sum()}")
print(f"Unique user IDs: {df['user_id'].nunique()}")

# Final validation summary
print("\n6. FINAL VALIDATION SUMMARY")
print("-" * 60)

checks = {
    "Expected 1000 data rows": len(df) == 1000,
    "No exact duplicate rows": df.duplicated().sum() == 0,
    "No duplicate user IDs": df["user_id"].duplicated().sum() == 0,
    "No missing user IDs": df["user_id"].isnull().sum() == 0,
}

for check, passed in checks.items():
    print(f"{check}: {'PASS' if passed else 'CHECK'}")

print("\nValidation completed.")
print("Original and cleaned datasets were not modified.")
print("=" * 60)
