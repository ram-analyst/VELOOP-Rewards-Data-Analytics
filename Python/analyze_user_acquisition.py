
from pathlib import Path
import pandas as pd

# Locate the project folder
project_folder = Path(__file__).resolve().parent.parent

# Input and output paths
input_file = (
    project_folder
    / "Data"
    / "Cleaned_Data"
    / "VELOOP_Users_Cleaned.xlsx"
)

output_folder = project_folder / "Reports"
output_folder.mkdir(parents=True, exist_ok=True)

output_file = output_folder / "VELOOP_User_Acquisition_Analysis.xlsx"

print("=" * 60)
print("VELOOP USER ACQUISITION ANALYSIS")
print("=" * 60)

# Load cleaned user data
df = pd.read_excel(input_file, sheet_name="Users_Cleaned")

total_users = len(df)

# Helper function to calculate counts and percentages
def create_summary(column):
    summary = (
        df[column]
        .fillna("Missing / Unknown")
        .value_counts()
        .rename_axis(column)
        .reset_index(name="User_Count")
    )

    summary["Percentage"] = (
        summary["User_Count"] / total_users * 100
    ).round(2)

    return summary

# Create analysis summaries
acquisition_summary = create_summary("acquisition_source")
state_summary = create_summary("state")
city_summary = create_summary("city")
verification_summary = create_summary("email_verification_status")
onboarding_summary = create_summary("onboarding_status")

# Display results
print(f"\nTotal registered users: {total_users}")

summaries = {
    "ACQUISITION SOURCE": acquisition_summary,
    "STATE": state_summary,
    "CITY": city_summary,
    "EMAIL VERIFICATION": verification_summary,
    "ONBOARDING STATUS": onboarding_summary,
}

for title, summary in summaries.items():
    print(f"\n{title}")
    print("-" * 60)
    print(summary.to_string(index=False))

# Save results into an Excel workbook
with pd.ExcelWriter(output_file, engine="openpyxl") as writer:
    acquisition_summary.to_excel(
        writer, sheet_name="Acquisition_Source", index=False
    )
    state_summary.to_excel(
        writer, sheet_name="Users_By_State", index=False
    )
    city_summary.to_excel(
        writer, sheet_name="Users_By_City", index=False
    )
    verification_summary.to_excel(
        writer, sheet_name="Email_Verification", index=False
    )
    onboarding_summary.to_excel(
        writer, sheet_name="Onboarding_Status", index=False
    )

print("\n" + "=" * 60)
print("ANALYSIS COMPLETED")
print("=" * 60)
print(f"Excel report saved at:\n{output_file}")
print("\nOriginal and cleaned datasets were not modified.")
