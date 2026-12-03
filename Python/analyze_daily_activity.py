
from pathlib import Path
import pandas as pd

# Project folders
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "Data" / "Raw_Data" / "VELOOP_Simulated_User_Behavior_1000.xlsx"
OUTPUT_DIR = BASE_DIR / "Reports"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Read daily activity data
df = pd.read_excel(DATA_FILE, sheet_name="04_Daily_Activity")

# Convert activity date
df["activity_date"] = pd.to_datetime(df["activity_date"], errors="coerce")

print("=" * 60)
print("VELOOP DAILY ACTIVITY ANALYSIS")
print("=" * 60)

# 1. Overall summary
summary = pd.DataFrame({
    "Metric": [
        "Total Activity Records",
        "Unique Active Users",
        "First Activity Date",
        "Last Activity Date",
        "Total Sessions",
        "Total Events",
        "Total Tasks",
        "Total Completed Tasks",
        "Total Reward Activities",
        "Total XP Activities",
        "Average Session Duration (Minutes)",
        "Average Events Per Activity Record",
        "Average Completed Tasks Per Activity Record"
    ],
    "Value": [
        len(df),
        df["user_id"].nunique(),
        df["activity_date"].min(),
        df["activity_date"].max(),
        df["session_count"].sum(),
        df["event_count"].sum(),
        df["task_count"].sum(),
        df["completed_task_count"].sum(),
        df["reward_activity_count"].sum(),
        df["xp_activity_count"].sum(),
        round(df["session_duration_minutes"].mean(), 2),
        round(df["event_count"].mean(), 2),
        round(df["completed_task_count"].mean(), 2)
    ]
})

print("\n1. OVERALL SUMMARY")
print("-" * 60)
print(summary.to_string(index=False))

# 2. Daily activity summary
daily_summary = (
    df.groupby("activity_date", as_index=False)
    .agg(
        Daily_Active_Users=("user_id", "nunique"),
        Total_Sessions=("session_count", "sum"),
        Total_Events=("event_count", "sum"),
        Total_Tasks=("task_count", "sum"),
        Completed_Tasks=("completed_task_count", "sum"),
        Reward_Activities=("reward_activity_count", "sum"),
        XP_Activities=("xp_activity_count", "sum")
    )
    .sort_values("activity_date")
)

print("\n2. DAILY ACTIVITY SUMMARY")
print("-" * 60)
print(daily_summary.head(10).to_string(index=False))

# 3. Active flag distribution
active_status = (
    df["active_flag"]
    .fillna("Missing")
    .value_counts()
    .rename_axis("Active_Status")
    .reset_index(name="Records")
)

print("\n3. ACTIVE STATUS")
print("-" * 60)
print(active_status.to_string(index=False))

# 4. Feature activity flags
activity_flags = [
    "streak_activity",
    "daily_reward_claimed",
    "mission_activity",
    "spin_activity",
    "referral_activity",
    "wallet_activity"
]

flag_summary = []

for column in activity_flags:
    counts = df[column].fillna("Missing").value_counts()
    flag_summary.append({
        "Activity": column,
        "Yes_Count": counts.get("Yes", 0),
        "No_Count": counts.get("No", 0),
        "Missing_Count": df[column].isna().sum()
    })

feature_activity = pd.DataFrame(flag_summary)

print("\n4. FEATURE ACTIVITY")
print("-" * 60)
print(feature_activity.to_string(index=False))

# 5. Highest and lowest daily active users
highest_day = daily_summary.loc[
    daily_summary["Daily_Active_Users"].idxmax()
]

lowest_day = daily_summary.loc[
    daily_summary["Daily_Active_Users"].idxmin()
]

print("\n5. DAILY ACTIVITY HIGHLIGHTS")
print("-" * 60)
print(
    "Highest active users:",
    highest_day["Daily_Active_Users"],
    "on",
    highest_day["activity_date"].date()
)
print(
    "Lowest active users:",
    lowest_day["Daily_Active_Users"],
    "on",
    lowest_day["activity_date"].date()
)

# 6. Save Excel report
output_file = OUTPUT_DIR / "VELOOP_Daily_Activity_Analysis.xlsx"

with pd.ExcelWriter(output_file, engine="openpyxl") as writer:
    summary.to_excel(writer, sheet_name="Overall_Summary", index=False)
    daily_summary.to_excel(writer, sheet_name="Daily_Summary", index=False)
    active_status.to_excel(writer, sheet_name="Active_Status", index=False)
    feature_activity.to_excel(writer, sheet_name="Feature_Activity", index=False)

print("\n" + "=" * 60)
print("DAILY ACTIVITY ANALYSIS COMPLETED")
print("=" * 60)
print(f"Report saved to: {output_file}")
