
from pathlib import Path
import pandas as pd

PROJECT_FOLDER = Path(__file__).resolve().parent.parent
REPORT_FOLDER = PROJECT_FOLDER / "Reports"

REPORT_FOLDER.mkdir(exist_ok=True)

# Confirmed findings from our investigations
findings = [
    {
        "Area": "Task Activity",
        "Issue": "Missing task_completed_at",
        "Affected_Rows": 4219,
        "Conclusion": "Expected for Abandoned, Failed and Pending tasks",
        "Recommended_Action": "Keep blank; do not invent completion dates",
        "Status": "Explained"
    },
    {
        "Area": "Task Activity",
        "Issue": "Missing failure_reason",
        "Affected_Rows": 6275,
        "Conclusion": "Expected for Completed and Pending tasks",
        "Recommended_Action": "Keep blank; do not invent failure reasons",
        "Status": "Explained"
    },
    {
        "Area": "Event Data",
        "Issue": "Exact duplicate event rows",
        "Affected_Rows": 10,
        "Conclusion": "10 duplicated event records, each appearing twice",
        "Recommended_Action": "Remove one copy per pair in a separate cleaned dataset",
        "Status": "Confirmed"
    },
    {
        "Area": "User Data",
        "Issue": "Missing referral_source_detail",
        "Affected_Rows": 881,
        "Conclusion": "Reason for missing values not yet verified",
        "Recommended_Action": "Investigate referral and acquisition logic",
        "Status": "Needs Investigation"
    },
    {
        "Area": "User Data",
        "Issue": "Missing last_login_datetime",
        "Affected_Rows": 72,
        "Conclusion": "Reason for missing values not yet verified",
        "Recommended_Action": "Check whether users have never logged in",
        "Status": "Needs Investigation"
    },
    {
        "Area": "User Data",
        "Issue": "Missing values in Users_Messy_Audit",
        "Affected_Rows": 9,
        "Conclusion": "Nine other user columns have one missing value each",
        "Recommended_Action": "Investigate before deciding how to clean",
        "Status": "Needs Investigation"
    }
]

findings_df = pd.DataFrame(findings)

# Dataset summary
dataset_summary = pd.DataFrame([
    {
        "Dataset": "05_Task_Activity",
        "Total_Rows": 9846,
        "Finding": "Missing values investigated",
        "Result": "Patterns match task statuses"
    },
    {
        "Dataset": "10_Event_Data_Quality_Audit",
        "Total_Rows": 35714,
        "Finding": "10 exact duplicate rows",
        "Result": "10 duplicated event IDs"
    },
    {
        "Dataset": "Users_1000_Clean",
        "Total_Rows": 1000,
        "Finding": "Missing user information",
        "Result": "Further investigation required"
    },
    {
        "Dataset": "Users_Messy_Audit",
        "Total_Rows": 1008,
        "Finding": "Missing values and duplicates",
        "Result": "Further investigation required"
    }
])

output_file = REPORT_FOLDER / "VELOOP_Data_Quality_Summary.xlsx"

with pd.ExcelWriter(output_file, engine="openpyxl") as writer:
    findings_df.to_excel(
        writer,
        sheet_name="Quality_Summary",
        index=False
    )

    dataset_summary.to_excel(
        writer,
        sheet_name="Dataset_Summary",
        index=False
    )

print("=" * 60)
print("VELOOP DATA QUALITY SUMMARY")
print("=" * 60)

print("\nQuality findings:")
print(findings_df.to_string(index=False))

print("\nReport successfully created:")
print(output_file)
