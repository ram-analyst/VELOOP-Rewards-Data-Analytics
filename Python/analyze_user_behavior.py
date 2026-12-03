
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[1]

RAW_FILE = (
    BASE_DIR / "Data" / "Raw_Data"
    / "VELOOP_Simulated_User_Behavior_1000.xlsx"
)

OUTPUT_FILE = (
    BASE_DIR / "Reports"
    / "VELOOP_User_Behaviour_Analysis.xlsx"
)

# Read datasets
users = pd.read_excel(RAW_FILE, sheet_name="01_Users_1000")
events = pd.read_excel(RAW_FILE, sheet_name="03_Feature_Events")
daily = pd.read_excel(RAW_FILE, sheet_name="04_Daily_Activity")

print("=" * 60)
print("VELOOP INDIVIDUAL USER BEHAVIOUR ANALYSIS")
print("=" * 60)

# Create user-level event summary
user_events = events.groupby("user_id").agg(
    total_events=("event_id", "count"),
    unique_features=("feature_name", "nunique"),
    unique_sessions=("session_id", "nunique"),
    successful_events=(
        "event_status",
        lambda x: (x == "Success").sum()
    ),
    started_events=(
        "event_status",
        lambda x: (x == "Started").sum()
    ),
    abandoned_events=(
        "event_status",
        lambda x: (x == "Abandoned").sum()
    ),
    failed_events=(
        "event_status",
        lambda x: (x == "Failed").sum()
    )
).reset_index()

# Create daily activity summary
user_daily = daily.groupby("user_id").agg(
    active_days=("activity_date", "nunique"),
    total_daily_sessions=("session_count", "sum"),
    total_completed_tasks=("completed_task_count", "sum"),
    total_reward_activities=("reward_activity_count", "sum")
).reset_index()

# Combine all users with their activity
user_profile = users[["user_id"]].merge(
    user_events, on="user_id", how="left"
).merge(
    user_daily, on="user_id", how="left"
)

# Replace missing activity counts with zero
numeric_columns = [
    "total_events",
    "unique_features",
    "unique_sessions",
    "successful_events",
    "started_events",
    "abandoned_events",
    "failed_events",
    "active_days",
    "total_daily_sessions",
    "total_completed_tasks",
    "total_reward_activities"
]

user_profile[numeric_columns] = (
    user_profile[numeric_columns].fillna(0)
)

# Overall summary
overall = pd.DataFrame({
    "Metric": [
        "Total Registered Users",
        "Users With Feature Events",
        "Users Without Feature Events",
        "Average Events Per User",
        "Average Features Used Per User",
        "Average Unique Sessions Per User",
        "Average Active Days Per User",
        "Total Successful Events",
        "Total Abandoned Events",
        "Total Failed Events"
    ],
    "Value": [
        user_profile["user_id"].nunique(),
        (user_profile["total_events"] > 0).sum(),
        (user_profile["total_events"] == 0).sum(),
        round(user_profile["total_events"].mean(), 2),
        round(user_profile["unique_features"].mean(), 2),
        round(user_profile["unique_sessions"].mean(), 2),
        round(user_profile["active_days"].mean(), 2),
        int(user_profile["successful_events"].sum()),
        int(user_profile["abandoned_events"].sum()),
        int(user_profile["failed_events"].sum())
    ]
})

# Feature breadth distribution
feature_breadth = (
    user_profile["unique_features"]
    .value_counts()
    .sort_index()
    .rename_axis("Number_Of_Features_Used")
    .reset_index(name="Number_Of_Users")
)

# Event status summary
event_status = (
    events["event_status"]
    .value_counts()
    .rename_axis("Event_Status")
    .reset_index(name="Total_Events")
)

# Highest activity users
top_users = user_profile.sort_values(
    "total_events", ascending=False
).head(20)

# Display results
print("\nOVERALL SUMMARY")
print(overall.to_string(index=False))

print("\nFEATURE BREADTH DISTRIBUTION")
print(feature_breadth.to_string(index=False))

print("\nEVENT STATUS")
print(event_status.to_string(index=False))

print("\nTOP 20 USERS BY EVENT COUNT")
print(top_users.head(20).to_string(index=False))

# Save Excel report
with pd.ExcelWriter(OUTPUT_FILE, engine="openpyxl") as writer:
    overall.to_excel(
        writer, sheet_name="Overall_Summary", index=False
    )
    user_profile.to_excel(
        writer, sheet_name="User_Behaviour", index=False
    )
    feature_breadth.to_excel(
        writer, sheet_name="Feature_Breadth", index=False
    )
    event_status.to_excel(
        writer, sheet_name="Event_Status", index=False
    )
    top_users.to_excel(
        writer, sheet_name="Top_20_Users", index=False
    )

print("\n" + "=" * 60)
print("USER BEHAVIOUR REPORT CREATED SUCCESSFULLY")
print(OUTPUT_FILE)
print("=" * 60)
