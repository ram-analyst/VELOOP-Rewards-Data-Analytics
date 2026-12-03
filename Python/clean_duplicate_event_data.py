
from pathlib import Path
import pandas as pd

# Locate the main project folder
project_folder = Path(__file__).resolve().parent.parent

# Define input and output paths
input_file = (
    project_folder
    / "Data"
    / "Raw_Data"
    / "VELOOP_Simulated_User_Behavior_1000.xlsx"
)

output_folder = project_folder / "Data" / "Cleaned_Data"
output_file = output_folder / "VELOOP_Event_Data_Cleaned.xlsx"

# Create output folder if needed
output_folder.mkdir(parents=True, exist_ok=True)

print("=" * 55)
print("VELOOP EVENT DATA CLEANING")
print("=" * 55)

# Read the original event audit dataset
df = pd.read_excel(
    input_file,
    sheet_name="10_Event_Data_Quality_Audit"
)

original_rows = len(df)
original_duplicates = df.duplicated().sum()

print(f"\nOriginal rows: {original_rows}")
print(f"Exact duplicate rows: {original_duplicates}")

# Remove only exact duplicate rows
cleaned_df = df.drop_duplicates(keep="first").copy()

# Verify the cleaned data
cleaned_rows = len(cleaned_df)
remaining_duplicates = cleaned_df.duplicated().sum()
unique_event_ids = cleaned_df["event_id"].nunique()

# Save as a separate Excel workbook
cleaned_df.to_excel(
    output_file,
    sheet_name="Events_Cleaned",
    index=False
)

print("\nCLEANING RESULTS")
print("-" * 55)
print(f"Rows before cleaning: {original_rows}")
print(f"Duplicate rows removed: {original_rows - cleaned_rows}")
print(f"Rows after cleaning: {cleaned_rows}")
print(f"Remaining exact duplicates: {remaining_duplicates}")
print(f"Unique event IDs: {unique_event_ids}")

print("\nOutput saved successfully:")
print(output_file)

print("\nOriginal raw workbook was not modified.")
print("=" * 55)
