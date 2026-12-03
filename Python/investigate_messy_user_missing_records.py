
from pathlib import Path
import pandas as pd

# Find project folder
PROJECT_FOLDER = Path(__file__).resolve().parent.parent

# Original Excel workbook
FILE_PATH = (
    PROJECT_FOLDER
    / "Data"
    / "Raw_Data"
    / "VELoop_Rewards_Data_01.xlsx"
)

# Read messy user dataset
df = pd.read_excel(
    FILE_PATH,
    sheet_name="Users_Messy_Audit"
)

print("=" * 65)
print("INVESTIGATION OF OTHER MISSING USER VALUES")
print("=" * 65)

# Columns to investigate
columns_to_check = [
    "age",
    "gender",
    "registration_datetime",
    "city",
    "acquisition_source",
    "primary_device",
    "email_verification_status",
    "onboarding_status"
]

# Display missing records
for column in columns_to_check:

    print("\n" + "-" * 60)
    print("COLUMN:", column)

    missing_records = df[df[column].isnull()]

    print("Missing count:", len(missing_records))

    if not missing_records.empty:

        display_columns = [
            "user_id",
            "full_name",
            "email",
            "acquisition_source",
            "onboarding_status",
            "email_verification_status"
        ]

        display_columns = [
            col for col in display_columns
            if col in df.columns
        ]

        print(
            missing_records[display_columns]
            .to_string(index=False)
        )

# Final summary
print("\n" + "=" * 65)
print("INVESTIGATION COMPLETED")
print("Original Excel workbook was not modified.")
print("=" * 65)
