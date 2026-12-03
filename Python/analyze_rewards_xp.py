
from pathlib import Path
import pandas as pd

# Project folders
BASE_DIR = Path(__file__).resolve().parents[1]
RAW_FILE = BASE_DIR / "Data" / "Raw_Data" / "VELOOP_Simulated_User_Behavior_1000.xlsx"
OUTPUT_FILE = BASE_DIR / "Reports" / "VELOOP_Rewards_XP_Analysis.xlsx"

# Read source data
events = pd.read_excel(RAW_FILE, sheet_name="03_Feature_Events")
daily = pd.read_excel(RAW_FILE, sheet_name="04_Daily_Activity")

print("=" * 60)
print("VELOOP REWARDS AND XP ANALYSIS")
print("=" * 60)

# Overall summary
reward_events = events[events["reward_related_flag"] == "Yes"]
xp_events = events[events["xp_related_flag"] == "Yes"]

summary = pd.DataFrame({
    "Metric": [
        "Total Feature Events",
        "Reward-Related Events",
        "Non-Reward Events",
        "XP-Related Events",
        "Non-XP Events",
        "Reward Activities in Daily Data",
        "XP Activities in Daily Data"
    ],
    "Value": [
        len(events),
        len(reward_events),
        (events["reward_related_flag"] == "No").sum(),
        len(xp_events),
        (events["xp_related_flag"] == "No").sum(),
        daily["reward_activity_count"].sum(),
        daily["xp_activity_count"].sum()
    ]
})

# Reward events by feature and status
reward_by_feature = (
    reward_events
    .groupby(["feature_name", "event_status"])
    .size()
    .unstack(fill_value=0)
)

# XP events by feature and status
xp_by_feature = (
    xp_events
    .groupby(["feature_name", "event_status"])
    .size()
    .unstack(fill_value=0)
)

status_order = ["Started", "Success", "Abandoned", "Failed"]

reward_by_feature = reward_by_feature.reindex(
    columns=status_order, fill_value=0
)

xp_by_feature = xp_by_feature.reindex(
    columns=status_order, fill_value=0
)

reward_by_feature["Total_Events"] = reward_by_feature.sum(axis=1)
xp_by_feature["Total_Events"] = xp_by_feature.sum(axis=1)

# Validation between event flags and daily activity totals
validation = pd.DataFrame({
    "Metric": [
        "Reward-Related Events",
        "Daily Reward Activity Count",
        "Reward Count Difference",
        "XP-Related Events",
        "Daily XP Activity Count",
        "XP Count Difference"
    ],
    "Value": [
        len(reward_events),
        daily["reward_activity_count"].sum(),
        len(reward_events) - daily["reward_activity_count"].sum(),
        len(xp_events),
        daily["xp_activity_count"].sum(),
        len(xp_events) - daily["xp_activity_count"].sum()
    ]
})

print("\nOVERALL SUMMARY")
print(summary.to_string(index=False))

print("\nREWARD EVENTS BY FEATURE")
print(reward_by_feature.to_string())

print("\nXP EVENTS BY FEATURE")
print(xp_by_feature.to_string())

print("\nVALIDATION")
print(validation.to_string(index=False))

# Save Excel report
with pd.ExcelWriter(OUTPUT_FILE, engine="openpyxl") as writer:
    summary.to_excel(writer, sheet_name="Overall_Summary", index=False)
    reward_by_feature.to_excel(writer, sheet_name="Reward_By_Feature")
    xp_by_feature.to_excel(writer, sheet_name="XP_By_Feature")
    validation.to_excel(writer, sheet_name="Flag_Validation", index=False)

print("\n" + "=" * 60)
print("REPORT CREATED SUCCESSFULLY")
print(OUTPUT_FILE)
print("=" * 60)
