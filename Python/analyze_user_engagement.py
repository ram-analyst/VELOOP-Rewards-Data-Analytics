
from pathlib import Path
import pandas as pd

# Locate project folder
project_folder = Path(__file__).resolve().parent.parent

# Input and output paths
input_file = (
    project_folder
    / "Data"
    / "Raw_Data"
    / "VELOOP_Simulated_User_Behavior_1000.xlsx"
)

output_folder = project_folder / "Reports"
output_folder.mkdir(parents=True, exist_ok=True)

output_file = output_folder / "VELOOP_User_Engagement_Analysis.xlsx"

print("=" * 60)
print("VELOOP USER ENGAGEMENT ANALYSIS")
print("=" * 60)

# Load the three datasets
sessions = pd.read_excel(input_file, sheet_name="02_Sessions")
daily = pd.read_excel(input_file, sheet_name="04_Daily_Activity")
features = pd.read_excel(input_file, sheet_name="07_Feature_Usage")

# Convert date columns
sessions["session_start"] = pd.to_datetime(sessions["session_start"])
daily["activity_date"] = pd.to_datetime(daily["activity_date"])

# 1. Overall session summary
session_summary = pd.DataFrame({
    "Metric": [
        "Total Sessions",
        "Unique Users With Sessions",
        "Average Sessions Per User",
        "Average Session Duration (Seconds)",
        "Average Session Duration (Minutes)",
        "Average Events Per Session",
        "Average Features Per Session",
        "Missing Exit Feature Records"
    ],
    "Value": [
        len(sessions),
        sessions["user_id"].nunique(),
        round(len(sessions) / sessions["user_id"].nunique(), 2),
        round(sessions["session_duration_seconds"].mean(), 2),
        round(sessions["session_duration_seconds"].mean() / 60, 2),
        round(sessions["events_in_session"].mean(), 2),
        round(sessions["features_used_count"].mean(), 2),
        int(sessions["exit_feature"].isna().sum())
    ]
})

# 2. Session status summary
session_status = (
    sessions["session_status"]
    .value_counts()
    .rename_axis("Session_Status")
    .reset_index(name="Session_Count")
)

session_status["Percentage"] = (
    session_status["Session_Count"] / len(sessions) * 100
).round(2)

# 3. Daily active users
daily_users = (
    daily.groupby("activity_date")["user_id"]
    .nunique()
    .reset_index(name="Daily_Active_Users")
)

# 4. Daily activity summary
daily_summary = pd.DataFrame({
    "Metric": [
        "Total Daily Activity Records",
        "Unique Active Users",
        "Average Daily Active Users",
        "Highest Daily Active Users",
        "Total Sessions From Daily Activity",
        "Total Events From Daily Activity",
        "Total Completed Tasks",
        "Total Reward Activities"
    ],
    "Value": [
        len(daily),
        daily["user_id"].nunique(),
        round(daily_users["Daily_Active_Users"].mean(), 2),
        int(daily_users["Daily_Active_Users"].max()),
        int(daily["session_count"].sum()),
        int(daily["event_count"].sum()),
        int(daily["completed_task_count"].sum()),
        int(daily["reward_activity_count"].sum())
    ]
})

# 5. Feature usage summary
feature_summary = features.sort_values(
    "unique_users", ascending=False
).copy()

feature_summary["User_Reach_Percentage"] = (
    feature_summary["unique_users"] / 1000 * 100
).round(2)

# Display results
print("\n1. SESSION SUMMARY")
print("-" * 60)
print(session_summary.to_string(index=False))

print("\n2. SESSION STATUS")
print("-" * 60)
print(session_status.to_string(index=False))

print("\n3. DAILY ACTIVITY SUMMARY")
print("-" * 60)
print(daily_summary.to_string(index=False))

print("\n4. FEATURE USAGE - TOP 10")
print("-" * 60)
print(feature_summary.head(10).to_string(index=False))

print("\n5. DAILY ACTIVE USERS - FIRST 10 DATES")
print("-" * 60)
print(daily_users.head(10).to_string(index=False))

# Save all analysis results
with pd.ExcelWriter(output_file, engine="openpyxl") as writer:
    session_summary.to_excel(
        writer, sheet_name="Session_Summary", index=False
    )
    session_status.to_excel(
        writer, sheet_name="Session_Status", index=False
    )
    daily_summary.to_excel(
        writer, sheet_name="Daily_Summary", index=False
    )
    daily_users.to_excel(
        writer, sheet_name="Daily_Active_Users", index=False
    )
    feature_summary.to_excel(
        writer, sheet_name="Feature_Usage", index=False
    )

print("\n" + "=" * 60)
print("USER ENGAGEMENT ANALYSIS COMPLETED")
print("=" * 60)
print(f"Report saved at:\n{output_file}")
print("Original raw workbook was not modified.")
