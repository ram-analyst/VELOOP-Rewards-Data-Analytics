
from pathlib import Path
import pandas as pd

# Project folders
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "Data" / "Raw_Data" / "VELOOP_Simulated_User_Behavior_1000.xlsx"
OUTPUT_DIR = BASE_DIR / "Reports"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Read task activity data
df = pd.read_excel(DATA_FILE, sheet_name="05_Task_Activity")

# Convert date columns
date_columns = [
    "task_viewed_at",
    "task_started_at",
    "task_completed_at"
]

for column in date_columns:
    df[column] = pd.to_datetime(df[column], errors="coerce")

print("=" * 60)
print("VELOOP TASK ACTIVITY ANALYSIS")
print("=" * 60)

# 1. Overall summary
summary = pd.DataFrame({
    "Metric": [
        "Total Task Activity Records",
        "Unique Users",
        "Unique Tasks",
        "Unique Task Categories",
        "Completed Tasks",
        "Abandoned Tasks",
        "Failed Tasks",
        "Pending Tasks",
        "Missing Completion Timestamps",
        "Missing Failure Reasons"
    ],
    "Value": [
        len(df),
        df["user_id"].nunique(),
        df["task_id"].nunique(),
        df["task_category"].nunique(),
        (df["task_status"] == "Completed").sum(),
        (df["task_status"] == "Abandoned").sum(),
        (df["task_status"] == "Failed").sum(),
        (df["task_status"] == "Pending").sum(),
        df["task_completed_at"].isna().sum(),
        df["failure_reason"].isna().sum()
    ]
})

print("\n1. OVERALL SUMMARY")
print("-" * 60)
print(summary.to_string(index=False))

# 2. Task status analysis
status_analysis = (
    df["task_status"]
    .fillna("Missing")
    .value_counts()
    .rename_axis("Task_Status")
    .reset_index(name="Total_Records")
)

status_analysis["Percentage"] = (
    status_analysis["Total_Records"] / len(df) * 100
).round(2)

print("\n2. TASK STATUS")
print("-" * 60)
print(status_analysis.to_string(index=False))

# 3. Task category analysis
category_analysis = (
    df.groupby("task_category", dropna=False)
    .agg(
        Total_Records=("activity_id", "count"),
        Unique_Users=("user_id", "nunique"),
        Completed_Tasks=("task_status", lambda x: (x == "Completed").sum()),
        Abandoned_Tasks=("task_status", lambda x: (x == "Abandoned").sum()),
        Failed_Tasks=("task_status", lambda x: (x == "Failed").sum()),
        Pending_Tasks=("task_status", lambda x: (x == "Pending").sum())
    )
    .reset_index()
)

category_analysis["Completion_Rate_Percent"] = (
    category_analysis["Completed_Tasks"]
    / category_analysis["Total_Records"] * 100
).round(2)

print("\n3. TASK CATEGORY ANALYSIS")
print("-" * 60)
print(category_analysis.to_string(index=False))

# 4. Reward status analysis
reward_analysis = (
    df["reward_status"]
    .fillna("Missing")
    .value_counts()
    .rename_axis("Reward_Status")
    .reset_index(name="Total_Records")
)

reward_analysis["Percentage"] = (
    reward_analysis["Total_Records"] / len(df) * 100
).round(2)

print("\n4. REWARD STATUS")
print("-" * 60)
print(reward_analysis.to_string(index=False))

# 5. Failure reason analysis
failure_analysis = (
    df.loc[df["failure_reason"].notna(), "failure_reason"]
    .value_counts()
    .rename_axis("Failure_Reason")
    .reset_index(name="Total_Records")
)

print("\n5. FAILURE REASONS")
print("-" * 60)
print(failure_analysis.to_string(index=False))

# 6. Task completion time analysis
completed = df.loc[
    (df["task_status"] == "Completed")
    & df["task_started_at"].notna()
    & df["task_completed_at"].notna()
].copy()

completed["Completion_Time_Minutes"] = (
    completed["task_completed_at"] - completed["task_started_at"]
).dt.total_seconds() / 60

completion_time_summary = pd.DataFrame({
    "Metric": [
        "Completed Tasks With Valid Timestamps",
        "Average Completion Time (Minutes)",
        "Minimum Completion Time (Minutes)",
        "Maximum Completion Time (Minutes)"
    ],
    "Value": [
        len(completed),
        round(completed["Completion_Time_Minutes"].mean(), 2),
        round(completed["Completion_Time_Minutes"].min(), 2),
        round(completed["Completion_Time_Minutes"].max(), 2)
    ]
})

print("\n6. TASK COMPLETION TIME")
print("-" * 60)
print(completion_time_summary.to_string(index=False))

# 7. Save Excel report
output_file = OUTPUT_DIR / "VELOOP_Task_Activity_Analysis.xlsx"

with pd.ExcelWriter(output_file, engine="openpyxl") as writer:
    summary.to_excel(writer, sheet_name="Overall_Summary", index=False)
    status_analysis.to_excel(writer, sheet_name="Task_Status", index=False)
    category_analysis.to_excel(writer, sheet_name="Task_Category", index=False)
    reward_analysis.to_excel(writer, sheet_name="Reward_Status", index=False)
    failure_analysis.to_excel(writer, sheet_name="Failure_Reasons", index=False)
    completion_time_summary.to_excel(writer, sheet_name="Completion_Time", index=False)

print("\n" + "=" * 60)
print("TASK ACTIVITY ANALYSIS COMPLETED")
print("=" * 60)
print(f"Report saved to: {output_file}")
