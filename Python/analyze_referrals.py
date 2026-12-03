
from pathlib import Path
import pandas as pd

# Project paths
BASE_DIR = Path(__file__).resolve().parents[1]

RAW_FILE = (
    BASE_DIR / "Data" / "Raw_Data"
    / "VELOOP_Simulated_User_Behavior_1000.xlsx"
)

OUTPUT_FILE = (
    BASE_DIR / "Reports" / "VELOOP_Referral_Analysis.xlsx"
)

# Read source data
users = pd.read_excel(RAW_FILE, sheet_name="01_Users_1000")
events = pd.read_excel(RAW_FILE, sheet_name="03_Feature_Events")

print("=" * 60)
print("VELOOP REFERRAL ANALYSIS")
print("=" * 60)

# 1. Overall referral event summary
referral_events = events[events["feature_name"] == "Referral"].copy()

overall_summary = pd.DataFrame({
    "Metric": [
        "Total Referral Events",
        "Unique Users",
        "Unique Sessions",
        "Referral Page Views",
        "Referral Created Events",
        "Referral Shared Events",
        "Users With Referral Codes",
        "Users Without Referral Codes",
        "Unique Referral Codes",
        "Repeated Referral Codes",
        "Users Involved in Repeated Codes",
        "Friend/Family Referral Source Detail"
    ],
    "Value": [
        len(referral_events),
        referral_events["user_id"].nunique(),
        referral_events["session_id"].nunique(),
        (referral_events["event_name"] == "referral_page_viewed").sum(),
        (referral_events["event_name"] == "referral_created").sum(),
        (referral_events["event_name"] == "referral_shared").sum(),
        users["referral_code"].notna().sum(),
        users["referral_code"].isna().sum(),
        users["referral_code"].nunique(),
        users.loc[
            users["referral_code"].duplicated(keep=False),
            "referral_code"
        ].nunique(),
        users["referral_code"].duplicated(keep=False).sum(),
        (users["referral_source_detail"] == "Friend/Family").sum()
    ]
})

# 2. Referral events by event name and status
event_summary = (
    referral_events
    .groupby(["event_name", "event_status"])
    .size()
    .unstack(fill_value=0)
)

# 3. Acquisition source summary
acquisition_summary = (
    users["acquisition_source"]
    .fillna("Missing/Unknown")
    .value_counts()
    .rename_axis("Acquisition_Source")
    .reset_index(name="Users")
)

acquisition_summary["Percentage"] = (
    acquisition_summary["Users"] / len(users) * 100
).round(2)

# 4. Referral source detail summary
source_detail = (
    users["referral_source_detail"]
    .fillna("Missing/Unknown")
    .value_counts()
    .rename_axis("Referral_Source_Detail")
    .reset_index(name="Users")
)

# 5. Repeated referral codes
repeated_codes = users[
    users["referral_code"].duplicated(keep=False)
].sort_values("referral_code")[
    ["user_id", "referral_code", "acquisition_source",
     "referral_source_detail"]
]

# 6. Referral code summary
code_summary = pd.DataFrame({
    "Metric": [
        "Total Users",
        "Non-Missing Referral Codes",
        "Missing Referral Codes",
        "Unique Referral Codes",
        "Repeated Referral Codes",
        "Users Involved in Repeated Codes"
    ],
    "Value": [
        len(users),
        users["referral_code"].notna().sum(),
        users["referral_code"].isna().sum(),
        users["referral_code"].nunique(),
        users.loc[
            users["referral_code"].duplicated(keep=False),
            "referral_code"
        ].nunique(),
        users["referral_code"].duplicated(keep=False).sum()
    ]
})

# Display results
print("\nOVERALL SUMMARY")
print(overall_summary.to_string(index=False))

print("\nREFERRAL EVENTS")
print(event_summary.to_string())

print("\nACQUISITION SOURCES")
print(acquisition_summary.to_string(index=False))

print("\nREPEATED REFERRAL CODES")
print(repeated_codes.to_string(index=False))

# Save Excel report
with pd.ExcelWriter(OUTPUT_FILE, engine="openpyxl") as writer:
    overall_summary.to_excel(
        writer, sheet_name="Overall_Summary", index=False
    )
    event_summary.to_excel(
        writer, sheet_name="Referral_Events"
    )
    acquisition_summary.to_excel(
        writer, sheet_name="Acquisition_Sources", index=False
    )
    source_detail.to_excel(
        writer, sheet_name="Referral_Source_Detail", index=False
    )
    code_summary.to_excel(
        writer, sheet_name="Referral_Code_Summary", index=False
    )
    repeated_codes.to_excel(
        writer, sheet_name="Repeated_Codes", index=False
    )

print("\n" + "=" * 60)
print("REFERRAL REPORT CREATED SUCCESSFULLY")
print(OUTPUT_FILE)
print("=" * 60)
