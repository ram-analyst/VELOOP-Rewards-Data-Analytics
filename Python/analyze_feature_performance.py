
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

# Read feature event data
events = pd.read_excel(
    DATA_FILE,
    sheet_name="03_Feature_Events"
)

# Overall summary
total_events = len(events)
total_users = events["user_id"].nunique()
total_features = events["feature_name"].nunique()

overall_summary = pd.DataFrame({
    "Metric": [
        "Total Feature Events",
        "Unique Users",
        "Total Features",
        "Successful Events",
        "Started Events",
        "Abandoned Events",
        "Failed Events"
    ],
    "Value": [
        total_events,
        total_users,
        total_features,
        (events["event_status"] == "Success").sum(),
        (events["event_status"] == "Started").sum(),
        (events["event_status"] == "Abandoned").sum(),
        (events["event_status"] == "Failed").sum()
    ]
})

# Feature-level performance
feature_performance = events.groupby(
    "feature_name"
).agg(
    Total_Events=("event_id", "count"),
    Unique_Users=("user_id", "nunique"),
    Successful_Events=(
        "event_status",
        lambda x: (x == "Success").sum()
    ),
    Started_Events=(
        "event_status",
        lambda x: (x == "Started").sum()
    ),
    Abandoned_Events=(
        "event_status",
        lambda x: (x == "Abandoned").sum()
    ),
    Failed_Events=(
        "event_status",
        lambda x: (x == "Failed").sum()
    )
).reset_index()

# Calculate success rate
feature_performance["Success_Rate_Percent"] = (
    feature_performance["Successful_Events"]
    / feature_performance["Total_Events"] * 100
).round(2)

# Calculate event status percentages
feature_performance["Abandoned_Rate_Percent"] = (
    feature_performance["Abandoned_Events"]
    / feature_performance["Total_Events"] * 100
).round(2)

feature_performance["Failed_Rate_Percent"] = (
    feature_performance["Failed_Events"]
    / feature_performance["Total_Events"] * 100
).round(2)

# Sort by total events
feature_performance = feature_performance.sort_values(
    by="Total_Events",
    ascending=False
)

# Overall event status summary
status_summary = events.groupby(
    "event_status"
).agg(
    Total_Events=("event_id", "count"),
    Unique_Users=("user_id", "nunique")
).reset_index()

status_summary["Event_Percentage"] = (
    status_summary["Total_Events"] / total_events * 100
).round(2)

# Top and bottom features by success rate
top_features = feature_performance.sort_values(
    by="Success_Rate_Percent",
    ascending=False
).head(10)

bottom_features = feature_performance.sort_values(
    by="Success_Rate_Percent",
    ascending=True
).head(10)

# Save report
output_file = OUTPUT_DIR / "VELOOP_Feature_Performance_Analysis.xlsx"

with pd.ExcelWriter(output_file, engine="openpyxl") as writer:
    overall_summary.to_excel(
        writer,
        sheet_name="Overall_Summary",
        index=False
    )

    feature_performance.to_excel(
        writer,
        sheet_name="Feature_Performance",
        index=False
    )

    status_summary.to_excel(
        writer,
        sheet_name="Event_Status",
        index=False
    )

    top_features.to_excel(
        writer,
        sheet_name="Top_Features",
        index=False
    )

    bottom_features.to_excel(
        writer,
        sheet_name="Bottom_Features",
        index=False
    )

# Display results
print("=" * 65)
print("VELOOP FEATURE PERFORMANCE ANALYSIS")
print("=" * 65)

print("\n1. OVERALL SUMMARY")
print(overall_summary.to_string(index=False))

print("\n2. FEATURE PERFORMANCE")
print(feature_performance.to_string(index=False))

print("\n3. EVENT STATUS SUMMARY")
print(status_summary.to_string(index=False))

print("\n4. TOP 10 FEATURES BY SUCCESS RATE")
print(top_features[
    ["feature_name", "Total_Events", "Successful_Events",
     "Success_Rate_Percent"]
].to_string(index=False))

print("\n5. BOTTOM 10 FEATURES BY SUCCESS RATE")
print(bottom_features[
    ["feature_name", "Total_Events", "Successful_Events",
     "Success_Rate_Percent"]
].to_string(index=False))

print("\nReport saved:")
print(output_file)
