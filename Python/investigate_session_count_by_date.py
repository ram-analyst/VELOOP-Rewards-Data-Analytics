
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "Data" / "Raw_Data" / "VELOOP_Simulated_User_Behavior_1000.xlsx"
OUTPUT_DIR = BASE_DIR / "Reports"

sessions = pd.read_excel(DATA_FILE, sheet_name="02_Sessions")
daily = pd.read_excel(DATA_FILE, sheet_name="04_Daily_Activity")

# Convert dates to calendar dates
sessions["session_date"] = pd.to_datetime(
    sessions["session_start"]
).dt.date

daily["activity_date"] = pd.to_datetime(
    daily["activity_date"]
).dt.date

# Count sessions by user and date
session_counts = sessions.groupby(
    ["user_id", "session_date"]
).size().reset_index(name="Sessions_Count")

daily_counts = daily.groupby(
    ["user_id", "activity_date"]
)["session_count"].sum().reset_index()

daily_counts = daily_counts.rename(
    columns={"activity_date": "session_date",
             "session_count": "Daily_Activity_Count"}
)

# Compare both datasets by user and date
comparison = session_counts.merge(
    daily_counts,
    on=["user_id", "session_date"],
    how="outer"
).fillna(0)

comparison["Difference"] = (
    comparison["Sessions_Count"]
    - comparison["Daily_Activity_Count"]
)

# Summarize differences by date
date_summary = comparison.groupby("session_date").agg(
    Sessions_Count=("Sessions_Count", "sum"),
    Daily_Activity_Count=("Daily_Activity_Count", "sum"),
    Difference=("Difference", "sum")
).reset_index()

print("=" * 60)
print("SESSION COUNT COMPARISON BY DATE")
print("=" * 60)

print("\nDATE RANGE")
print("Sessions first date:", sessions["session_date"].min())
print("Sessions last date:", sessions["session_date"].max())
print("Daily Activity first date:", daily["activity_date"].min())
print("Daily Activity last date:", daily["activity_date"].max())

print("\nDATE SUMMARY")
print(date_summary.to_string(index=False))

print("\nTOTAL DIFFERENCE:", comparison["Difference"].sum())

# Save report
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
output_file = OUTPUT_DIR / "VELOOP_Session_Count_By_Date.xlsx"

with pd.ExcelWriter(output_file, engine="openpyxl") as writer:
    date_summary.to_excel(writer, sheet_name="Date_Summary", index=False)
    comparison.to_excel(writer, sheet_name="User_Date_Comparison", index=False)

print("\nReport saved:", output_file)
