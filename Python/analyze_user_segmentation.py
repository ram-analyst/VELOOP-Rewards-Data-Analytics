
from pathlib import Path
import pandas as pd

# Project paths
BASE_DIR = Path(__file__).resolve().parents[1]

RAW_FILE = (
    BASE_DIR / "Data" / "Raw_Data"
    / "VELOOP_Simulated_User_Behavior_1000.xlsx"
)

OUTPUT_FILE = (
    BASE_DIR / "Reports"
    / "VELOOP_User_Segmentation_Analysis.xlsx"
)

# Read datasets
users = pd.read_excel(RAW_FILE, sheet_name="01_Users_1000")
daily = pd.read_excel(RAW_FILE, sheet_name="04_Daily_Activity")

print("=" * 60)
print("VELOOP USER SEGMENTATION ANALYSIS")
print("=" * 60)

# Create age groups
users["age_group"] = pd.cut(
    users["age"],
    bins=[17, 24, 34, 39],
    labels=["18-24", "25-34", "35-39"]
)

# Calculate activity for each user
activity = daily.groupby("user_id").agg(
    active_days=("activity_date", "nunique"),
    total_sessions=("session_count", "sum"),
    total_events=("event_count", "sum"),
    completed_tasks=("completed_task_count", "sum"),
    reward_activities=("reward_activity_count", "sum")
).reset_index()

# Combine user information and activity
data = users.merge(
    activity,
    on="user_id",
    how="left"
)

# Users without daily activity receive zero activity counts
activity_columns = [
    "active_days",
    "total_sessions",
    "total_events",
    "completed_tasks",
    "reward_activities"
]

data[activity_columns] = data[activity_columns].fillna(0)

# Define segmentation fields
segment_columns = {
    "Age_Group": "age_group",
    "Gender": "gender",
    "State": "state",
    "Acquisition_Source": "acquisition_source",
    "Primary_Device": "primary_device",
    "Platform": "platform",
    "Account_Status": "account_status",
    "Verification_Status": "verification_status",
    "Onboarding_Status": "onboarding_status"
}

# Create segment summaries
segment_reports = {}

for sheet_name, column in segment_columns.items():

    report = data.groupby(
        column,
        observed=True,
        dropna=False
    ).agg(
        Users=("user_id", "nunique"),
        Users_With_Activity=("active_days", lambda x: (x > 0).sum()),
        Average_Active_Days=("active_days", "mean"),
        Average_Sessions=("total_sessions", "mean"),
        Average_Events=("total_events", "mean"),
        Average_Completed_Tasks=("completed_tasks", "mean"),
        Average_Reward_Activities=("reward_activities", "mean")
    ).reset_index()

    report = report.rename(columns={column: "Segment"})
    report = report.round(2)

    segment_reports[sheet_name] = report

# Overall summary
overall = pd.DataFrame({
    "Metric": [
        "Total Registered Users",
        "Users With Daily Activity",
        "Users Without Daily Activity",
        "Average Age",
        "Average Active Days Per User",
        "Average Sessions Per User",
        "Average Events Per User",
        "Total Completed Tasks",
        "Total Reward Activities"
    ],
    "Value": [
        data["user_id"].nunique(),
        (data["active_days"] > 0).sum(),
        (data["active_days"] == 0).sum(),
        round(data["age"].mean(), 2),
        round(data["active_days"].mean(), 2),
        round(data["total_sessions"].mean(), 2),
        round(data["total_events"].mean(), 2),
        int(data["completed_tasks"].sum()),
        int(data["reward_activities"].sum())
    ]
})

# Display important results
print("\nOVERALL SUMMARY")
print(overall.to_string(index=False))

for sheet_name in [
    "Age_Group",
    "Acquisition_Source",
    "Primary_Device",
    "Account_Status",
    "Onboarding_Status"
]:
    print("\n" + sheet_name.upper())
    print(segment_reports[sheet_name].to_string(index=False))

# Save Excel report
with pd.ExcelWriter(OUTPUT_FILE, engine="openpyxl") as writer:

    overall.to_excel(
        writer,
        sheet_name="Overall_Summary",
        index=False
    )

    for sheet_name, report in segment_reports.items():
        report.to_excel(
            writer,
            sheet_name=sheet_name,
            index=False
        )

print("\n" + "=" * 60)
print("USER SEGMENTATION REPORT CREATED SUCCESSFULLY")
print(OUTPUT_FILE)
print("=" * 60)
