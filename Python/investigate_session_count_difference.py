
from pathlib import Path
import pandas as pd

# Project folders
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "Data" / "Raw_Data" / "VELOOP_Simulated_User_Behavior_1000.xlsx"
OUTPUT_DIR = BASE_DIR / "Reports"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Read the two datasets
sessions = pd.read_excel(DATA_FILE, sheet_name="02_Sessions")
daily = pd.read_excel(DATA_FILE, sheet_name="04_Daily_Activity")

# Count sessions for each user in the Sessions dataset
session_by_user = sessions.groupby("user_id").agg(
    Sessions_Sheet_Count=("session_id", "nunique")
)

# Sum daily session counts for each user
daily_by_user = daily.groupby("user_id").agg(
    Daily_Activity_Session_Count=("session_count", "sum")
)

# Compare both datasets user by user
comparison = session_by_user.join(
    daily_by_user, how="outer"
).fillna(0).reset_index()

comparison["Difference"] = (
    comparison["Sessions_Sheet_Count"]
    - comparison["Daily_Activity_Session_Count"]
)

comparison["Match_Status"] = comparison["Difference"].apply(
    lambda x: "Match" if x == 0 else "Mismatch"
)

# Create summary
summary = pd.DataFrame({
    "Metric": [
        "Total sessions in Sessions dataset",
        "Total sessions in Daily Activity",
        "Overall difference",
        "Users compared",
        "Users with matching counts",
        "Users with mismatching counts",
        "Users with more sessions in Sessions dataset",
        "Users with more sessions in Daily Activity"
    ],
    "Value": [
        comparison["Sessions_Sheet_Count"].sum(),
        comparison["Daily_Activity_Session_Count"].sum(),
        comparison["Difference"].sum(),
        len(comparison),
        (comparison["Match_Status"] == "Match").sum(),
        (comparison["Match_Status"] == "Mismatch").sum(),
        (comparison["Difference"] > 0).sum(),
        (comparison["Difference"] < 0).sum()
    ]
})

# Show results
print("=" * 60)
print("SESSION COUNT DIFFERENCE INVESTIGATION")
print("=" * 60)

print("\nOVERALL SUMMARY")
print(summary.to_string(index=False))

mismatches = comparison[
    comparison["Match_Status"] == "Mismatch"
].sort_values("Difference", ascending=False)

print("\nTOP 20 USERS WITH DIFFERENT SESSION COUNTS")
if len(mismatches) > 0:
    print(mismatches.head(20).to_string(index=False))
else:
    print("All users have matching session counts.")

# Save results to Excel
output_file = OUTPUT_DIR / "VELOOP_Session_Count_Comparison.xlsx"

with pd.ExcelWriter(output_file, engine="openpyxl") as writer:
    summary.to_excel(writer, sheet_name="Summary", index=False)
    comparison.to_excel(writer, sheet_name="User_Comparison", index=False)

print("\nReport saved successfully:")
print(output_file)
