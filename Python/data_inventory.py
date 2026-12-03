
from pathlib import Path
import pandas as pd

# Project folders
PROJECT_FOLDER = Path(__file__).resolve().parent.parent
RAW_DATA_FOLDER = PROJECT_FOLDER / "Data" / "Raw_Data"
REPORT_FOLDER = PROJECT_FOLDER / "Reports"

# Create Reports folder if needed
REPORT_FOLDER.mkdir(parents=True, exist_ok=True)

# Find Excel workbooks
workbooks = list(RAW_DATA_FOLDER.glob("*.xlsx"))

inventory_results = []
missing_results = []

print("=" * 65)
print("VELOOP REWARDS - DATA INVENTORY")
print("Classification: Simulated data")
print("=" * 65)

for workbook in workbooks:
    print(f"\nWORKBOOK: {workbook.name}")

    sheets = pd.read_excel(workbook, sheet_name=None)

    for sheet_name, df in sheets.items():

        missing_by_column = df.isnull().sum()
        duplicate_count = int(df.duplicated().sum())
        missing_count = int(missing_by_column.sum())

        inventory_results.append({
            "Workbook": workbook.name,
            "Worksheet": sheet_name,
            "Rows": len(df),
            "Columns": len(df.columns),
            "Missing_Cells": missing_count,
            "Duplicate_Rows": duplicate_count
        })

        for column, count in missing_by_column.items():
            if count > 0:
                missing_results.append({
                    "Workbook": workbook.name,
                    "Worksheet": sheet_name,
                    "Column": column,
                    "Missing_Values": int(count)
                })

        print(
            f"{sheet_name}: "
            f"Rows={len(df):,}, "
            f"Columns={len(df.columns):,}, "
            f"Missing={missing_count:,}, "
            f"Duplicates={duplicate_count:,}"
        )

# Convert results into DataFrames
inventory_df = pd.DataFrame(inventory_results)
missing_df = pd.DataFrame(missing_results)

# Save report
report_path = REPORT_FOLDER / "VELOOP_Data_Inventory_Report.xlsx"

with pd.ExcelWriter(report_path, engine="openpyxl") as writer:
    inventory_df.to_excel(
        writer, sheet_name="Data_Inventory", index=False
    )
    missing_df.to_excel(
        writer, sheet_name="Missing_Values", index=False
    )

print("\n" + "=" * 65)
print("DATA INVENTORY COMPLETED")
print(f"Excel report saved at: {report_path}")
print("=" * 65)
