
from pathlib import Path
import pandas as pd

# Locate the project folder
project_folder = Path(__file__).resolve().parent.parent

# Cleaned event dataset
input_file = (
    project_folder
    / "Data"
    / "Cleaned_Data"
    / "VELOOP_Event_Data_Cleaned.xlsx"
)

print("=" * 60)
print("VELOOP CLEANED EVENT DATA VALIDATION")
print("=" * 60)

# Load cleaned event data
df = pd.read_excel(input_file, sheet_name="Events_Cleaned")

# Dataset information
print("\n1. DATASET INFORMATION")
print("-" * 60)
print(f"Total rows: {len(df)}")
print(f"Total columns: {len(df.columns)}")
print(f"Total cells: {df.shape[0] * df.shape[1]}")

# Duplicate checks
print("\n2. DUPLICATE CHECK")
print("-" * 60)
print(f"Exact duplicate rows: {df.duplicated().sum()}")
print(f"Duplicate event IDs: {df['event_id'].duplicated().sum()}")
print(f"Unique event IDs: {df['event_id'].nunique()}")

# Missing values
print("\n3. MISSING VALUE CHECK")
print("-" * 60)
missing_values = df.isnull().sum()

for column, count in missing_values.items():
    if count > 0:
        print(f"{column}: {count}")

print(f"\nTotal missing cells: {int(missing_values.sum())}")

# Column data types
print("\n4. COLUMN DATA TYPES")
print("-" * 60)
for column, data_type in df.dtypes.items():
    print(f"{column}: {data_type}")

# Event ID validation
print("\n5. EVENT ID VALIDATION")
print("-" * 60)
print(f"Missing event IDs: {df['event_id'].isnull().sum()}")
print(f"Unique event IDs: {df['event_id'].nunique()}")

# Final validation
print("\n6. FINAL VALIDATION SUMMARY")
print("-" * 60)

checks = {
    "Expected 35704 event rows": len(df) == 35704,
    "No exact duplicate rows": df.duplicated().sum() == 0,
    "No duplicate event IDs": df["event_id"].duplicated().sum() == 0,
    "No missing event IDs": df["event_id"].isnull().sum() == 0,
}

for check, passed in checks.items():
    print(f"{check}: {'PASS' if passed else 'CHECK'}")

print("\nValidation completed.")
print("Original and cleaned datasets were not modified.")
print("=" * 60)
