
from pathlib import Path
import pandas as pd

# Project folder
PROJECT_FOLDER = Path(__file__).resolve().parent.parent

# Raw Excel file
FILE_PATH = (
    PROJECT_FOLDER
    / "Data"
    / "Raw_Data"
    / "VELoop_Rewards_Data_01.xlsx"
)

SHEET_NAME = "Users_1000_Clean"

# Read the original dataset without changing it
df = pd.read_excel(FILE_PATH, sheet_name=SHEET_NAME)

print("=" * 60)
print("USER DATA MISSING VALUE INVESTIGATION")
print("=" * 60)

print("\n1. DATASET SHAPE")
print(f"Rows: {df.shape[0]}")
print(f"Columns: {df.shape[1]}")

print("\n2. ALL COLUMN NAMES")
for column in df.columns:
    print("-", column)

print("\n3. MISSING VALUES")
missing = df.isnull().sum()
print(missing[missing > 0])

# Investigate referral source detail
print("\n4. REFERRAL SOURCE DETAIL INVESTIGATION")

if "referral_source_detail" in df.columns:
    print("\nMissing referral_source_detail:")
    print(df["referral_source_detail"].isnull().sum())

    if "acquisition_source" in df.columns:
        print("\nAcquisition source vs referral source detail:")
        print(
            pd.crosstab(
                df["acquisition_source"],
                df["referral_source_detail"].isnull(),
                margins=True
            )
        )
else:
    print("referral_source_detail column not found.")

# Investigate last login datetime
print("\n5. LAST LOGIN DATETIME INVESTIGATION")

if "last_login_datetime" in df.columns:
    print("\nMissing last_login_datetime:")
    print(df["last_login_datetime"].isnull().sum())

    if "onboarding_status" in df.columns:
        print("\nOnboarding status vs missing last login:")
        print(
            pd.crosstab(
                df["onboarding_status"],
                df["last_login_datetime"].isnull(),
                margins=True
            )
        )

    if "email_verification_status" in df.columns:
        print("\nEmail verification status vs missing last login:")
        print(
            pd.crosstab(
                df["email_verification_status"],
                df["last_login_datetime"].isnull(),
                margins=True
            )
        )
else:
    print("last_login_datetime column not found.")

print("\n6. INVESTIGATION COMPLETED")
print("Original Excel file was not modified.")
