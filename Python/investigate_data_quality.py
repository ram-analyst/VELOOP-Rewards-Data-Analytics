
from pathlib import Path
import pandas as pd

# Project folder paths
PROJECT_FOLDER = Path(__file__).resolve().parent.parent
RAW_FOLDER = PROJECT_FOLDER / "Data" / "Raw_Data"

# Load the task activity worksheet
file_path = RAW_FOLDER / "VELOOP_Simulated_User_Behavior_1000.xlsx"

df = pd.read_excel(
    file_path,
    sheet_name="05_Task_Activity"
)

print("=" * 65)
print("TASK ACTIVITY DATA INVESTIGATION")
print("=" * 65)

# 1. Display all column names
print("\n1. COLUMN NAMES")
print(df.columns.tolist())

# 2. Display data types
print("\n2. DATA TYPES")
print(df.dtypes)

# 3. Display task status-related information
print("\n3. MISSING VALUES BY COLUMN")
print(df.isna().sum())

# 4. Show rows where completion timestamp is missing
print("\n4. SAMPLE ROWS WITH MISSING task_completed_at")
print(
    df[df["task_completed_at"].isna()]
    .head(10)
    .to_string(index=False)
)

# 5. Show rows where failure reason is missing
print("\n5. SAMPLE ROWS WITH MISSING failure_reason")
print(
    df[df["failure_reason"].isna()]
    .head(10)
    .to_string(index=False)
)

# 6. Check whether other columns explain the missing values
print("\n6. MISSING VALUE PATTERNS")
for column in df.columns:
    if column not in ["task_completed_at", "failure_reason"]:
        print(f"\nChecking column: {column}")
        print(
            df.groupby(
                df["task_completed_at"].isna(),
                dropna=False
            )[column]
            .value_counts(dropna=False)
            .head(10)
        )

print("\n" + "=" * 65)
print("INVESTIGATION COMPLETED")
print("=" * 65)
