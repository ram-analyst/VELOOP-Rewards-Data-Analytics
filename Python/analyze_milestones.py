
from pathlib import Path
import pandas as pd

# Project folders
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "Data" / "Raw_Data" / "VELOOP_Simulated_User_Behavior_1000.xlsx"
OUTPUT_DIR = BASE_DIR / "Reports"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Read milestone data
df = pd.read_excel(DATA_FILE, sheet_name="06_Milestones")

# Convert milestone date
df["milestone_datetime"] = pd.to_datetime(
    df["milestone_datetime"], errors="coerce"
)

print("=" * 60)
print("VELOOP MILESTONE ANALYSIS")
print("=" * 60)

# 1. Overall summary
summary = pd.DataFrame({
    "Metric": [
        "Total Milestone Records",
        "Unique Users",
        "Unique Milestone Types",
        "Unique Source Events",
        "Unique Sessions",
        "Missing User IDs",
        "Missing Milestone Dates",
        "Missing Session IDs",
        "Minimum Milestone Value",
        "Maximum Milestone Value",
        "Average Milestone Value"
    ],
    "Value": [
        len(df),
        df["user_id"].nunique(),
        df["milestone_type"].nunique(),
        df["source_event"].nunique(),
        df["session_id"].nunique(),
        df["user_id"].isna().sum(),
        df["milestone_datetime"].isna().sum(),
        df["session_id"].isna().sum(),
        df["milestone_value"].min(),
        df["milestone_value"].max(),
        round(df["milestone_value"].mean(), 2)
    ]
})

print("\n1. OVERALL SUMMARY")
print("-" * 60)
print(summary.to_string(index=False))

# 2. Milestones by type
milestone_type_analysis = (
    df.groupby("milestone_type", dropna=False)
    .agg(
        Total_Milestones=("user_id", "size"),
        Unique_Users=("user_id", "nunique"),
        Average_Value=("milestone_value", "mean")
    )
    .reset_index()
)

milestone_type_analysis["Average_Value"] = (
    milestone_type_analysis["Average_Value"].round(2)
)

milestone_type_analysis = milestone_type_analysis.sort_values(
    "Total_Milestones", ascending=False
)

print("\n2. MILESTONES BY TYPE")
print("-" * 60)
print(milestone_type_analysis.to_string(index=False))

# 3. Milestones by source event
source_event_analysis = (
    df.groupby("source_event", dropna=False)
    .agg(
        Total_Milestones=("user_id", "size"),
        Unique_Users=("user_id", "nunique")
    )
    .reset_index()
    .sort_values("Total_Milestones", ascending=False)
)

print("\n3. MILESTONES BY SOURCE EVENT")
print("-" * 60)
print(source_event_analysis.to_string(index=False))

# 4. Milestone value statistics
value_summary = df["milestone_value"].describe().reset_index()
value_summary.columns = ["Statistic", "Value"]

print("\n4. MILESTONE VALUE STATISTICS")
print("-" * 60)
print(value_summary.to_string(index=False))

# 5. Milestones by date
daily_milestones = (
    df.dropna(subset=["milestone_datetime"])
    .assign(
        milestone_date=lambda x: x["milestone_datetime"].dt.date
    )
    .groupby("milestone_date", as_index=False)
    .agg(
        Total_Milestones=("user_id", "size"),
        Unique_Users=("user_id", "nunique")
    )
    .sort_values("milestone_date")
)

print("\n5. DAILY MILESTONE ACTIVITY")
print("-" * 60)
print(daily_milestones.head(10).to_string(index=False))

# 6. Save Excel report
output_file = OUTPUT_DIR / "VELOOP_Milestone_Analysis.xlsx"

with pd.ExcelWriter(output_file, engine="openpyxl") as writer:
    summary.to_excel(writer, sheet_name="Overall_Summary", index=False)
    milestone_type_analysis.to_excel(
        writer, sheet_name="Milestone_Types", index=False
    )
    source_event_analysis.to_excel(
        writer, sheet_name="Source_Events", index=False
    )
    value_summary.to_excel(
        writer, sheet_name="Milestone_Values", index=False
    )
    daily_milestones.to_excel(
        writer, sheet_name="Daily_Milestones", index=False
    )

print("\n" + "=" * 60)
print("MILESTONE ANALYSIS COMPLETED")
print("=" * 60)
print(f"Report saved to: {output_file}")
