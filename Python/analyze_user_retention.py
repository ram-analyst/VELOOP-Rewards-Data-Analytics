
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_FILE = (
    BASE_DIR
    / "Data"
    / "Raw_Data"
    / "VELOOP_Simulated_User_Behavior_1000.xlsx"
)

OUTPUT_DIR = BASE_DIR / "Reports"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Read daily activity data
daily = pd.read_excel(
    DATA_FILE,
    sheet_name="04_Daily_Activity"
)

# Convert activity date
daily["activity_date"] = pd.to_datetime(
    daily["activity_date"]
).dt.date

# Calculate active days for each user
user_activity = daily.groupby("user_id").agg(
    Active_Days=("activity_date", "nunique"),
    Total_Activity_Records=("activity_date", "count"),
    Total_Sessions=("session_count", "sum"),
    Total_Events=("event_count", "sum"),
    Total_Completed_Tasks=("completed_task_count", "sum")
).reset_index()

# Categorize users by number of active days
def classify_user(days):
    if days == 1:
        return "One Active Day"
    elif days <= 7:
        return "2 to 7 Active Days"
    elif days <= 30:
        return "8 to 30 Active Days"
    else:
        return "More Than 30 Active Days"

user_activity["Activity_Category"] = (
    user_activity["Active_Days"].apply(classify_user)
)

# Overall summary
total_users = user_activity["user_id"].nunique()

repeat_users = (
    user_activity["Active_Days"] > 1
).sum()

one_day_users = (
    user_activity["Active_Days"] == 1
).sum()

overall_summary = pd.DataFrame({
    "Metric": [
        "Total Active Users",
        "Users Active on One Day",
        "Users Active on Multiple Days",
        "Repeat Activity Rate (%)",
        "Average Active Days Per User",
        "Maximum Active Days",
        "Total Activity Records"
    ],
    "Value": [
        total_users,
        one_day_users,
        repeat_users,
        round(repeat_users / total_users * 100, 2)
        if total_users else 0,
        round(user_activity["Active_Days"].mean(), 2),
        user_activity["Active_Days"].max(),
        len(daily)
    ]
})

# Activity category summary
category_summary = user_activity.groupby(
    "Activity_Category"
).agg(
    Users=("user_id", "count"),
    Average_Active_Days=("Active_Days", "mean")
).reset_index()

category_summary["User_Percentage"] = (
    category_summary["Users"] / total_users * 100
).round(2)

category_summary["Average_Active_Days"] = (
    category_summary["Average_Active_Days"].round(2)
)

# Most active users
most_active_users = user_activity.sort_values(
    by=["Active_Days", "Total_Sessions"],
    ascending=[False, False]
).head(20)

# Save results
output_file = OUTPUT_DIR / "VELOOP_User_Retention_Analysis.xlsx"

with pd.ExcelWriter(output_file, engine="openpyxl") as writer:
    overall_summary.to_excel(
        writer,
        sheet_name="Overall_Summary",
        index=False
    )

    category_summary.to_excel(
        writer,
        sheet_name="Activity_Categories",
        index=False
    )

    user_activity.to_excel(
        writer,
        sheet_name="User_Activity",
        index=False
    )

    most_active_users.to_excel(
        writer,
        sheet_name="Top_20_Users",
        index=False
    )

# Display results
print("=" * 65)
print("VELOOP USER RETENTION ANALYSIS")
print("=" * 65)

print("\n1. OVERALL SUMMARY")
print(overall_summary.to_string(index=False))

print("\n2. ACTIVITY CATEGORY SUMMARY")
print(category_summary.to_string(index=False))

print("\n3. TOP 10 MOST ACTIVE USERS")
print(most_active_users.head(10).to_string(index=False))

print("\nReport saved:")
print(output_file)
