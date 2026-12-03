
from pathlib import Path
import pandas as pd

# Locate project folder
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
print("DUPLICATE USER RECORD INVESTIGATION")
print("=" * 65)

# 1. Total records
print("\n1. DATASET INFORMATION")
print("Total rows:", len(df))

# 2. Exact duplicate rows
print("\n2. EXACT DUPLICATE ROWS")

duplicate_rows = df[df.duplicated(keep=False)]

print("Rows involved in duplicate groups:", len(duplicate_rows))
print("Duplicate copies beyond first occurrence:", df.duplicated().sum())

# 3. Repeated user IDs
print("\n3. REPEATED USER IDs")

repeated_ids = df[
    df["user_id"].duplicated(keep=False)
].sort_values("user_id")

print("Rows with repeated user IDs:", len(repeated_ids))
print("Number of repeated user IDs:", repeated_ids["user_id"].nunique())

# 4. Check whether repeated IDs have identical records
print("\n4. CHECK RECORDS FOR EACH REPEATED USER ID")

for user_id, group in repeated_ids.groupby("user_id"):

    print("\nUser ID:", user_id)
    print("Number of records:", len(group))

    # Compare all columns in the records
    identical = group.nunique(dropna=False).max() == 1

    if identical:
        print("Result: All records are identical.")
    else:
        print("Result: Records contain differences.")

        different_columns = [
            column
            for column in group.columns
            if group[column].nunique(dropna=False) > 1
        ]

        print("Columns with differences:", different_columns)

# 5. Final summary
print("\n5. FINAL SUMMARY")
print("Original rows:", len(df))
print("Rows after removing exact duplicates:", len(df.drop_duplicates()))
print("Unique user IDs:", df["user_id"].nunique())

print("\nInvestigation completed.")
print("Original Excel workbook was not modified.")
print("=" * 65)
