
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "Data" / "Raw_Data" / "VELOOP_Simulated_User_Behavior_1000.xlsx"
OUTPUT_DIR = BASE_DIR / "Reports"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

sessions = pd.read_excel(DATA_FILE, sheet_name="02_Sessions")
daily = pd.read_excel(DATA_FILE, sheet_name="04_Daily_Activity")

sessions["activity_date"] = pd.to_datetime(
    sessions["session_start"]
).dt.date

daily["activity_date"] = pd.to_datetime(
    daily["activity_date"]
).dt.date

# Count actual sessions by user and date
session_counts = sessions.groupby(
    ["user_id", "activity_date"]
).agg(
    Sessions_Count=("session_id", "nunique")
).reset_index()

# Summarize daily activity by user and date
daily_summary = daily.groupby(
    ["user_id", "activity_date"]
).agg(
    Daily_Activity_Rows=("user_id", "size"),
    Daily_Session_Count=("session_count", "sum"),
    Daily_Event_Count=("event_count", "sum"),
    Daily_Task_Count=("task_count", "sum"),
    Daily_Reward_Count=("reward_activity_count", "sum")
).reset_index()

# Match the two datasets
comparison = session_counts.merge(
    daily_summary,
    on=["user_id", "activity_date"],
    how="left"
)

# Replace missing counts with zero
count_columns = [
    "Daily_Activity_Rows",
    "Daily_Session_Count",
    "Daily_Event_Count",
    "Daily_Task_Count",
    "Daily_Reward_Count"
]

comparison[count_columns] = comparison[count_columns].fillna(0)

# Keep sessions with no positive daily session count
no_daily_session_count = comparison[
    comparison["Daily_Session_Count"] == 0
].copy()

# Categorize the records
no_daily_session_count["Investigation_Category"] = (
    no_daily_session_count["Daily_Activity_Rows"].apply(
        lambda x: "Daily Activity row exists, but session count is zero"
        if x > 0
        else "No matching Daily Activity row"
    )
)

category_summary = no_daily_session_count.groupby(
    "Investigation_Category"
).agg(
    User_Date_Combinations=("user_id", "count"),
    Actual_Sessions=("Sessions_Count", "sum"),
    Daily_Activity_Rows=("Daily_Activity_Rows", "sum"),
    Daily_Events=("Daily_Event_Count", "sum"),
    Daily_Tasks=("Daily_Task_Count", "sum"),
    Daily_Rewards=("Daily_Reward_Count", "sum")
).reset_index()

print("=" * 65)
print("SESSIONS WITHOUT DAILY SESSION COUNTS")
print("=" * 65)

print("\nCATEGORY SUMMARY")
print(category_summary.to_string(index=False))

print("\nTOTAL USER-DATE COMBINATIONS:",
      len(no_daily_session_count))

print("\nSAMPLE RECORDS")
print(no_daily_session_count.head(20).to_string(index=False))

# Save report
output_file = OUTPUT_DIR / "VELOOP_Sessions_Without_Daily_Counts.xlsx"

with pd.ExcelWriter(output_file, engine="openpyxl") as writer:
    category_summary.to_excel(
        writer, sheet_name="Category_Summary", index=False
    )
    no_daily_session_count.to_excel(
        writer, sheet_name="Detailed_Records", index=False
    )

print("\nReport saved:")
print(output_file)
