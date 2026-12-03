
from pathlib import Path
import pandas as pd

PROJECT_FOLDER = Path(__file__).resolve().parent.parent
RAW_FOLDER = PROJECT_FOLDER / "Data" / "Raw_Data"

file_path = RAW_FOLDER / "VELOOP_Simulated_User_Behavior_1000.xlsx"

df = pd.read_excel(
    file_path,
    sheet_name="10_Event_Data_Quality_Audit"
)

print("=" * 65)
print("DUPLICATE EVENT INVESTIGATION")
print("=" * 65)

# 1. Count exact duplicate rows
duplicate_count = df.duplicated().sum()

print("\n1. EXACT DUPLICATE ROW COUNT")
print(duplicate_count)

# 2. Display all copies of duplicated rows
duplicates = df[df.duplicated(keep=False)].sort_values(
    by=df.columns.tolist()
)

print("\n2. ALL DUPLICATE RECORDS")
print(duplicates.to_string(index=False))

# 3. Check duplicate event IDs
print("\n3. DUPLICATE EVENT IDs")

duplicate_ids = df[
    df["event_id"].duplicated(keep=False)
].sort_values("event_id")

print("Rows with repeated event IDs:", len(duplicate_ids))
print(duplicate_ids.to_string(index=False))

# 4. Summary
print("\n4. SUMMARY")
print("Total rows:", len(df))
print("Exact duplicate rows:", duplicate_count)
print("Rows involved in duplicate groups:", len(duplicates))
print("Unique event IDs:", df["event_id"].nunique())
print("Repeated event ID rows:", len(duplicate_ids))

print("\n" + "=" * 65)
print("INVESTIGATION COMPLETED")
print("=" * 65)
