
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "Data" / "Raw_Data" / "VELOOP_Simulated_User_Behavior_1000.xlsx"
OUTPUT_DIR = BASE_DIR / "Reports"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

sessions = pd.read_excel(DATA_FILE, sheet_name="02_Sessions")
daily = pd.read_excel(DATA_FILE, sheet_name="04_Daily_Activity")

# Convert timestamps into calendar dates
sessions["session_date"] = pd.to_datetime(
    sessions["session_start"]
).dt.date

daily["activity_date"] = pd.to_datetime(
    daily["activity_date"]
).dt.date

# Count actual session records for each user and date
session_counts = sessions.groupby(
    ["user_id", "session_date"]
).agg(
    Sessions_Count=("session_id", "nunique")
).reset_index()

# Sum daily activity session counts for each user and date
daily_counts = daily.groupby(
    ["user_id", "activity_date"]
).agg(
    Daily_Activity_Count=("session_count", "sum")
).reset_index()

daily_counts = daily_counts.rename(
    columns={"activity_date": "session_date"}
)

# Compare user and date combinations
comparison = session_counts.merge(
    daily_counts,
    on=["user_id", "session_date"],
    how="outer"
).fillna(0)

comparison["Difference"] = (
    comparison["Sessions_Count"]
    - comparison["Daily_Activity_Count"]
)

mismatches = comparison[
    comparison["Difference"] != 0
].copy()

mismatches = mismatches.sort_values(
    "Difference", ascending=False
)

# Find actual session records for mismatching combinations
session_details = sessions.merge(
    mismatches[["user_id", "session_date", "Difference"]],
    on=["user_id", "session_date"],
    how="inner"
)

session_details = session_details[
    ["user_id", "session_date", "session_id",
     "session_start", "session_end", "session_status"]
]

# Print findings
print("=" * 60)
print("MISMATCHING SESSION RECORD INVESTIGATION")
print("=" * 60)

print("\nTOTAL MISMATCHING USER-DATE COMBINATIONS:", len(mismatches))

print("\nTOTAL POSITIVE DIFFERENCE:",
      mismatches.loc[mismatches["Difference"] > 0, "Difference"].sum())

print("TOTAL NEGATIVE DIFFERENCE:",
      mismatches.loc[mismatches["Difference"] < 0, "Difference"].sum())

print("\nTOP 20 MISMATCHING USER-DATE COMBINATIONS:")
print(mismatches.head(20).to_string(index=False))

print("\nSAMPLE ACTUAL SESSION RECORDS:")
print(session_details.head(30).to_string(index=False))

# Save investigation workbook
output_file = OUTPUT_DIR / "VELOOP_Session_Mismatch_Details.xlsx"

with pd.ExcelWriter(output_file, engine="openpyxl") as writer:
    mismatches.to_excel(
        writer, sheet_name="Mismatch_Details", index=False
    )
    session_details.to_excel(
        writer, sheet_name="Session_Records", index=False
    )

print("\nInvestigation report saved:")
print(output_file)
