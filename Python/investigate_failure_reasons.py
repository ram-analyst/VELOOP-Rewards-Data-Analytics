
from pathlib import Path
import pandas as pd

PROJECT_FOLDER = Path(__file__).resolve().parent.parent
RAW_FOLDER = PROJECT_FOLDER / "Data" / "Raw_Data"

file_path = RAW_FOLDER / "VELOOP_Simulated_User_Behavior_1000.xlsx"

df = pd.read_excel(
    file_path,
    sheet_name="05_Task_Activity"
)

print("=" * 60)
print("FAILURE REASON INVESTIGATION")
print("=" * 60)

# 1. Compare task status with missing failure reasons
df["failure_reason_missing"] = df["failure_reason"].isna()

print("\n1. TASK STATUS VS MISSING FAILURE REASONS")
print(
    pd.crosstab(
        df["task_status"],
        df["failure_reason_missing"],
        margins=True
    )
)

# 2. Check missing failure reasons by reward status
print("\n2. REWARD STATUS VS MISSING FAILURE REASONS")
print(
    pd.crosstab(
        df["reward_status"],
        df["failure_reason_missing"],
        margins=True
    )
)

# 3. Find failed or abandoned tasks without a failure reason
print("\n3. FAILED OR ABANDONED TASKS WITHOUT FAILURE REASON")

problem_rows = df[
    df["task_status"].isin(["Failed", "Abandoned"])
    & df["failure_reason"].isna()
]

print("Number of affected rows:", len(problem_rows))
print(problem_rows.head(10).to_string(index=False))

# 4. Find completed tasks that have a failure reason
print("\n4. COMPLETED TASKS WITH A FAILURE REASON")

unexpected_rows = df[
    (df["task_status"] == "Completed")
    & df["failure_reason"].notna()
]

print("Number of affected rows:", len(unexpected_rows))
print(unexpected_rows.head(10).to_string(index=False))

print("\n" + "=" * 60)
print("INVESTIGATION COMPLETED")
print("=" * 60)
