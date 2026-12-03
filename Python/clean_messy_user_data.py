
from pathlib import Path
import pandas as pd

# Find the main project folder
project_folder = Path(__file__).resolve().parent.parent

# Define input and output file paths
input_file = project_folder / "Data" / "Raw_Data" / "VELoop_Rewards_Data_01.xlsx"
output_folder = project_folder / "Data" / "Cleaned_Data"
output_file = output_folder / "VELOOP_Users_Cleaned.xlsx"

# Create output folder if it does not exist
output_folder.mkdir(parents=True, exist_ok=True)

print("=" * 55)
print("VELOOP USER DATA CLEANING")
print("=" * 55)

# Read the original messy user dataset
df = pd.read_excel(input_file, sheet_name="Users_Messy_Audit")

original_rows = len(df)
original_duplicates = df.duplicated().sum()

print(f"\nOriginal rows: {original_rows}")
print(f"Exact duplicate rows: {original_duplicates}")

# Remove only exact duplicate records
cleaned_df = df.drop_duplicates(keep="first").copy()

# Check the cleaned dataset
cleaned_rows = len(cleaned_df)
remaining_duplicates = cleaned_df.duplicated().sum()
unique_user_ids = cleaned_df["user_id"].nunique()

# Save the cleaned dataset separately
cleaned_df.to_excel(
    output_file,
    sheet_name="Users_Cleaned",
    index=False
)

print("\nCLEANING RESULTS")
print("-" * 55)
print(f"Rows before cleaning: {original_rows}")
print(f"Duplicate rows removed: {original_rows - cleaned_rows}")
print(f"Rows after cleaning: {cleaned_rows}")
print(f"Remaining exact duplicates: {remaining_duplicates}")
print(f"Unique user IDs: {unique_user_ids}")
print(f"Missing values preserved: {int(cleaned_df.isna().sum().sum())}")

print("\nOutput saved successfully:")
print(output_file)

print("\nOriginal raw workbook was not modified.")
print("=" * 55)
