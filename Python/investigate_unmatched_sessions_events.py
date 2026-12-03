
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "Data" / "Raw_Data" / "VELOOP_Simulated_User_Behavior_1000.xlsx"
OUTPUT_DIR = BASE_DIR / "Reports"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Read datasets
sessions = pd.read_excel(DATA_FILE, sheet_name="02_Sessions")
daily = pd.read_excel(DATA_FILE, sheet_name="04_Daily_Activity")
events = pd.read_excel(DATA_FILE, sheet_name="03_Feature_Events")

# Convert session timestamps to dates
sessions["activity_date"] = pd.to_datetime(
    sessions["session_start"]
).dt.date

daily["activity_date"] = pd.to_datetime(
    daily["activity_date"]
).dt.date

# Find user-date combinations that have sessions but no daily row
daily_keys = daily[["user_id", "activity_date"]].drop_duplicates()

unmatched = sessions.merge(
    daily_keys,
    on=["user_id", "activity_date"],
    how="left",
    indicator=True
)

unmatched = unmatched[
    unmatched["_merge"] == "left_only"
].copy()

# Count feature events for each session
event_counts = events.groupby("session_id").agg(
    Actual_Event_Records=("event_id", "count")
).reset_index()

# Match unmatched sessions with feature events
details = unmatched.merge(
    event_counts,
    on="session_id",
    how="left"
)

details["Actual_Event_Records"] = (
    details["Actual_Event_Records"].fillna(0)
)

details["Event_Match_Status"] = details[
    "Actual_Event_Records"
].apply(
    lambda x: "Has Feature Events" if x > 0
    else "No Feature Events"
)

# Summary
summary = details.groupby("Event_Match_Status").agg(
    Session_Records=("session_id", "count"),
    Total_Expected_Events=("events_in_session", "sum"),
    Actual_Feature_Event_Records=("Actual_Event_Records", "sum")
).reset_index()

print("=" * 65)
print("UNMATCHED SESSION FEATURE EVENT INVESTIGATION")
print("=" * 65)

print("\nUNMATCHED SESSION RECORDS:", len(details))

print("\nEVENT COVERAGE SUMMARY")
print(summary.to_string(index=False))

print("\nTOTAL EXPECTED EVENTS:",
      details["events_in_session"].sum())

print("TOTAL ACTUAL FEATURE EVENT RECORDS:",
      details["Actual_Event_Records"].sum())

print("\nSAMPLE SESSION DETAILS")
columns = [
    "user_id",
    "session_date" if "session_date" in details.columns else "activity_date",
    "session_id",
    "events_in_session",
    "Actual_Event_Records",
    "Event_Match_Status"
]
print(details[columns].head(25).to_string(index=False))

# Save report
output_file = OUTPUT_DIR / "VELOOP_Unmatched_Session_Event_Analysis.xlsx"

with pd.ExcelWriter(output_file, engine="openpyxl") as writer:
    summary.to_excel(writer, sheet_name="Event_Summary", index=False)
    details.to_excel(writer, sheet_name="Session_Details", index=False)

print("\nReport saved:")
print(output_file)
