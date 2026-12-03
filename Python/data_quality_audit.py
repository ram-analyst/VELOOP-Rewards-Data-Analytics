
from pathlib import Path
import pandas as pd

# Project paths
PROJECT_FOLDER = Path(__file__).resolve().parent.parent
RAW_FOLDER = PROJECT_FOLDER / "Data" / "Raw_Data"
REPORT_FOLDER = PROJECT_FOLDER / "Reports"

# Input workbooks
user_file = RAW_FOLDER / "VELoop_Rewards_Data_01.xlsx"
behavior_file = RAW_FOLDER / "VELOOP_Simulated_User_Behavior_1000.xlsx"

# Store audit findings
audit_results = []

def audit_missing_values(workbook, sheet_name):
    df = pd.read_excel(workbook, sheet_name=sheet_name)

    for column in df.columns:
        missing_count = int(df[column].isna().sum())

        if missing_count > 0:
            audit_results.append({
                "Workbook": workbook.name,
                "Worksheet": sheet_name,
                "Issue_Type": "Missing Values",
                "Column": column,
                "Affected_Rows": missing_count,
                "Total_Rows": len(df),
                "Percentage": round(
                    missing_count / len(df) * 100, 2
                )
            })

def audit_duplicates(workbook, sheet_name):
    df = pd.read_excel(workbook, sheet_name=sheet_name)

    duplicate_count = int(df.duplicated().sum())

    audit_results.append({
        "Workbook": workbook.name,
        "Worksheet": sheet_name,
        "Issue_Type": "Duplicate Rows",
        "Column": "Entire Row",
        "Affected_Rows": duplicate_count,
        "Total_Rows": len(df),
        "Percentage": round(
            duplicate_count / len(df) * 100, 2
        )
    })

# 1. User data audit
audit_missing_values(user_file, "Users_1000_Clean")
audit_missing_values(user_file, "Users_Messy_Audit")

# 2. Task activity audit
audit_missing_values(behavior_file, "05_Task_Activity")

# 3. Event audit
audit_duplicates(
    behavior_file,
    "10_Event_Data_Quality_Audit"
)

# Create audit report
audit_df = pd.DataFrame(audit_results)

output_file = REPORT_FOLDER / "VELOOP_Data_Quality_Audit.xlsx"

with pd.ExcelWriter(output_file, engine="openpyxl") as writer:
    audit_df.to_excel(
        writer,
        sheet_name="Quality_Findings",
        index=False
    )

print("=" * 60)
print("VELOOP DATA QUALITY AUDIT")
print("=" * 60)

print(audit_df.to_string(index=False))

print("\nAudit report saved successfully:")
print(output_file)
