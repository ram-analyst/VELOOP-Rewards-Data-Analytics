
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "Data" / "Raw_Data" / "VELOOP_Simulated_User_Behavior_1000.xlsx"
OUTPUT_DIR = BASE_DIR / "Reports"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Read source datasets
sessions = pd.read_excel(DATA_FILE, sheet_name="02_Sessions")
events = pd.read_excel(DATA_FILE, sheet_name="03_Feature_Events")
daily = pd.read_excel(DATA_FILE, sheet_name="04_Daily_Activity")

# Count actual feature events for every session
event_counts = events.groupby("session_id").agg(
    Actual_Event_Records=("event_id", "count")
).reset_index()

# Match event counts to every session
comparison = sessions.merge(
    event_counts,
    on="session_id",
    how="left"
)

comparison["Actual_Event_Records"] = (
    comparison["Actual_Event_Records"].fillna(0)
)

comparison["Event_Count_Difference"] = (
    comparison["events_in_session"]
    - comparison["Actual_Event_Records"]
)

# Categorize event-count comparison
def classify(row):
    if row["Actual_Event_Records"] == 0:
        return "No Feature Events"
    elif row["Event_Count_Difference"] == 0:
        return "Exact Event Count Match"
    elif row["Event_Count_Difference"] > 0:
        return "Expected Count Greater"
    else:
        return "Actual Count Greater"

comparison["Event_Match_Status"] = comparison.apply(
    classify, axis=1
)

# Count sessions with Daily Activity records
sessions["activity_date"] = pd.to_datetime(
    sessions["session_start"]
).dt.date

daily["activity_date"] = pd.to_datetime(
    daily["activity_date"]
).dt.date

daily_keys = daily[["user_id", "activity_date"]].drop_duplicates()

comparison = comparison.merge(
    sessions[["session_id", "user_id", "activity_date"]],
    on=["session_id", "user_id"],
    how="left"
)

comparison = comparison.merge(
    daily_keys.assign(Has_Daily_Activity="Yes"),
    on=["user_id", "activity_date"],
    how="left"
)

comparison["Has_Daily_Activity"] = (
    comparison["Has_Daily_Activity"].fillna("No")
)

# Overall event-count summary
event_summary = comparison.groupby(
    "Event_Match_Status"
).agg(
    Session_Records=("session_id", "count"),
    Expected_Events=("events_in_session", "sum"),
    Actual_Event_Records=("Actual_Event_Records", "sum")
).reset_index()

# Compare event consistency by Daily Activity coverage
coverage_summary = comparison.groupby(
    "Has_Daily_Activity"
).agg(
    Session_Records=("session_id", "count"),
    Expected_Events=("events_in_session", "sum"),
    Actual_Event_Records=("Actual_Event_Records", "sum"),
    Sessions_With_No_Events=(
        "Actual_Event_Records",
        lambda x: (x == 0).sum()
    )
).reset_index()

print("=" * 65)
print("FULL SESSION AND FEATURE EVENT VALIDATION")
print("=" * 65)

print("\nTOTAL SESSION RECORDS:", len(comparison))
print("TOTAL EXPECTED EVENTS:", comparison["events_in_session"].sum())
print("TOTAL ACTUAL FEATURE EVENTS:", comparison["Actual_Event_Records"].sum())

print("\nEVENT COUNT MATCH STATUS")
print(event_summary.to_string(index=False))

print("\nDAILY ACTIVITY COVERAGE COMPARISON")
print(coverage_summary.to_string(index=False))

print("\nSAMPLE SESSIONS WITH NO FEATURE EVENTS")
no_events = comparison[
    comparison["Actual_Event_Records"] == 0
]

print(no_events[
    ["session_id", "user_id", "events_in_session",
     "Actual_Event_Records", "Has_Daily_Activity"]
].head(20).to_string(index=False))

# Save workbook
output_file = OUTPUT_DIR / "VELOOP_Full_Session_Event_Validation.xlsx"

with pd.ExcelWriter(output_file, engine="openpyxl") as writer:
    event_summary.to_excel(writer, sheet_name="Event_Summary", index=False)
    coverage_summary.to_excel(writer, sheet_name="Daily_Coverage", index=False)
    comparison.to_excel(writer, sheet_name="Session_Details", index=False)

print("\nReport saved:")
print(output_file)
