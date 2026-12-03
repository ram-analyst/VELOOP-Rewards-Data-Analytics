
from pathlib import Path
import pandas as pd

# Project folders
PROJECT_DIR = Path(__file__).resolve().parent.parent
RAW_FILE = PROJECT_DIR / "Data" / "Raw_Data" / "VELOOP_Simulated_User_Behavior_1000.xlsx"
OUTPUT_DIR = PROJECT_DIR / "Reports"
OUTPUT_DIR.mkdir(exist_ok=True)

print("=" * 60)
print("VELOOP FEATURE EVENTS ANALYSIS")
print("=" * 60)

# Read feature events
events = pd.read_excel(RAW_FILE, sheet_name="03_Feature_Events")

# Convert event date/time
events["event_datetime"] = pd.to_datetime(
    events["event_datetime"], errors="coerce"
)

# 1. Overall summary
summary = pd.DataFrame({
    "Metric": [
        "Total Feature Events",
        "Unique Users",
        "Unique Sessions",
        "Unique Features",
        "Missing Event IDs",
        "Duplicate Event IDs"
    ],
    "Value": [
        len(events),
        events["user_id"].nunique(),
        events["session_id"].nunique(),
        events["feature_name"].nunique(),
        events["event_id"].isna().sum(),
        events["event_id"].duplicated().sum()
    ]
})

# 2. Events by feature
feature_analysis = (
    events.groupby("feature_name")
    .agg(
        Total_Events=("event_id", "count"),
        Unique_Users=("user_id", "nunique"),
        Unique_Sessions=("session_id", "nunique")
    )
    .reset_index()
    .sort_values("Total_Events", ascending=False)
)

# 3. Events by event name
event_name_analysis = (
    events.groupby("event_name")
    .size()
    .reset_index(name="Total_Events")
    .sort_values("Total_Events", ascending=False)
)

# 4. Events by event status
event_status_analysis = (
    events.groupby("event_status")
    .size()
    .reset_index(name="Total_Events")
    .sort_values("Total_Events", ascending=False)
)

# 4. Events by date
events["event_date"] = events["event_datetime"].dt.date

daily_events = (
    events.groupby("event_date")
    .agg(
        Total_Events=("event_id", "count"),
        Unique_Users=("user_id", "nunique")
    )
    .reset_index()
    .sort_values("event_date")
)

# Print results
print("\n1. OVERALL SUMMARY")
print("-" * 60)
print(summary.to_string(index=False))

print("\n2. EVENTS BY FEATURE")
print("-" * 60)
print(feature_analysis.to_string(index=False))

print("\n3. EVENTS BY EVENT NAME")
print("-" * 60)
print(event_name_analysis.to_string(index=False))

print("\n4. EVENTS BY EVENT STATUS")
print("-" * 60)
print(event_status_analysis.to_string(index=False))

# Save Excel report
output_file = OUTPUT_DIR / "VELOOP_Feature_Events_Analysis.xlsx"

with pd.ExcelWriter(output_file, engine="openpyxl") as writer:
    summary.to_excel(writer, sheet_name="Overall_Summary", index=False)
    feature_analysis.to_excel(writer, sheet_name="Events_By_Feature", index=False)
    event_name_analysis.to_excel(writer, sheet_name="Events_By_Name", index=False)
    event_status_analysis.to_excel(writer, sheet_name="Events_By_Status", index=False)
    daily_events.to_excel(writer, sheet_name="Daily_Events", index=False)