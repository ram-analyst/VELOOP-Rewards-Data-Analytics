
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "Data" / "Raw_Data" / "VELOOP_Simulated_User_Behavior_1000.xlsx"
OUTPUT_DIR = BASE_DIR / "Reports"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

sessions = pd.read_excel(DATA_FILE, sheet_name="02_Sessions")
daily = pd.read_excel(DATA_FILE, sheet_name="04_Daily_Activity")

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

# Compare both datasets
comparison = session_counts.merge(
    daily_counts,
    on=["user_id", "session_date"],
    how="outer"
).fillna(0)

comparison["Difference"] = (
    comparison["Sessions_Count"]
    - comparison["Daily_Activity_Count"]
)

# Categorize mismatches
def classify(row):
    if row["Sessions_Count"] > 0 and row["Daily_Activity_Count"] == 0:
        return "Sessions Only - No Daily Activity Count"
    elif row["Sessions_Count"] == 0 and row["Daily_Activity_Count"] > 0:
        return "Daily Activity Only - No Session Record"
    elif row["Difference"] > 0:
        return "Sessions Count Greater"
    elif row["Difference"] < 0:
        return "Daily Activity Count Greater"
    else:
        return "Match"

comparison["Mismatch_Category"] = comparison.apply(
    classify, axis=1
)

mismatches = comparison[
    comparison["Difference"] != 0
].copy()

category_summary = mismatches.groupby(
    "Mismatch_Category"
).agg(
    User_Date_Combinations=("user_id", "count"),
    Total_Sessions_Count=("Sessions_Count", "sum"),
    Total_Daily_Activity_Count=("Daily_Activity_Count", "sum"),
    Net_Difference=("Difference", "sum")
).reset_index()

print("=" * 65)
print("SESSION MISMATCH CATEGORY INVESTIGATION")
print("=" * 65)

print("\nCATEGORY SUMMARY")
print(category_summary.to_string(index=False))

print("\nNEGATIVE DIFFERENCE RECORDS")
negative = mismatches[mismatches["Difference"] < 0]
if len(negative) > 0:
    print(negative.to_string(index=False))
else:
    print("No negative differences found.")

print("\nSESSIONS WITH ZERO DAILY ACTIVITY COUNT")
zero_daily = mismatches[
    mismatches["Daily_Activity_Count"] == 0
]
print("Number of combinations:", len(zero_daily))
print("Total session records:", zero_daily["Sessions_Count"].sum())

# Save results
output_file = OUTPUT_DIR / "VELOOP_Session_Mismatch_Categories.xlsx"

with pd.ExcelWriter(output_file, engine="openpyxl") as writer:
    category_summary.to_excel(
        writer, sheet_name="Category_Summary", index=False
    )
    mismatches.to_excel(
        writer, sheet_name="Mismatch_Details", index=False
    )

print("\nReport saved:")
print(output_file)
