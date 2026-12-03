
from pathlib import Path
import pandas as pd

# ============================================================
# VELOOP DATA MODEL RELATIONSHIP VALIDATION
# ============================================================

PROJECT_DIR = Path(__file__).resolve().parent.parent

SOURCE_FILE = (
    PROJECT_DIR
    / "Data"
    / "Raw_Data"
    / "VELOOP_Simulated_User_Behavior_1000.xlsx"
)

OUTPUT_DIR = PROJECT_DIR / "Data_Model"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_FILE = OUTPUT_DIR / "VELOOP_Relationship_Validation.xlsx"


# ============================================================
# 1. LOAD SOURCE TABLES
# ============================================================

print("=" * 65)
print("VELOOP DATA MODEL RELATIONSHIP VALIDATION")
print("=" * 65)

if not SOURCE_FILE.exists():
    raise FileNotFoundError(f"Source workbook not found: {SOURCE_FILE}")

sheets = {
    "DimUser": "01_Users_1000",
    "FactSessions": "02_Sessions",
    "FactFeatureEvents": "03_Feature_Events",
    "FactDailyActivity": "04_Daily_Activity",
    "FactTaskActivity": "05_Task_Activity",
    "FactMilestones": "06_Milestones",
}

tables = {}

for model_name, sheet_name in sheets.items():
    tables[model_name] = pd.read_excel(
        SOURCE_FILE,
        sheet_name=sheet_name
    )

    print(
        f"Loaded {model_name}: "
        f"{len(tables[model_name]):,} rows"
    )


# ============================================================
# 2. HELPER FUNCTIONS
# ============================================================

relationship_results = []
key_results = []
date_results = []


def add_relationship_result(
    relationship_id,
    from_table,
    from_column,
    to_table,
    to_column,
    from_rows,
    to_rows,
    duplicate_keys,
    missing_from_keys,
    missing_to_keys,
    orphan_keys,
    status,
    explanation
):
    relationship_results.append({
        "Relationship_ID": relationship_id,
        "From_Table": from_table,
        "From_Column": from_column,
        "To_Table": to_table,
        "To_Column": to_column,
        "From_Rows": from_rows,
        "To_Rows": to_rows,
        "Duplicate_From_Keys": duplicate_keys,
        "Missing_From_Keys": missing_from_keys,
        "Missing_To_Keys": missing_to_keys,
        "Orphan_To_Keys": orphan_keys,
        "Validation_Status": status,
        "Explanation": explanation
    })


def validate_relationship(
    relationship_id,
    from_table,
    from_column,
    to_table,
    to_column
):
    parent = tables[from_table][from_column]
    child = tables[to_table][to_column]

    parent_clean = parent.dropna()
    child_clean = child.dropna()

    duplicate_keys = int(parent_clean.duplicated().sum())
    missing_parent = int(parent.isna().sum())
    missing_child = int(child.isna().sum())

    parent_values = set(parent_clean.astype(str))
    child_values = set(child_clean.astype(str))

    orphan_values = child_values - parent_values
    orphan_count = len(orphan_values)

    if duplicate_keys > 0:
        status = "FAIL"
        explanation = "Parent-side key contains duplicates."

    elif missing_parent > 0:
        status = "FAIL"
        explanation = "Parent-side key contains missing values."

    elif orphan_count > 0:
        status = "FAIL"
        explanation = "Child records contain keys not found in parent."

    elif missing_child > 0:
        status = "REVIEW"
        explanation = (
            "Non-matching child keys are missing. "
            "Investigate before finalising the relationship."
        )

    else:
        status = "PASS"
        explanation = "Unique parent key and all child keys matched."

    add_relationship_result(
        relationship_id,
        from_table,
        from_column,
        to_table,
        to_column,
        len(parent),
        len(child),
        duplicate_keys,
        missing_parent,
        missing_child,
        orphan_count,
        status,
        explanation
    )

    print(
        f"{relationship_id}: {from_table} -> {to_table}: "
        f"{status}"
    )


def validate_candidate_key(
    table_name,
    column_name,
    table,
    description
):
    values = table[column_name]

    result = {
        "Table": table_name,
        "Column": column_name,
        "Description": description,
        "Total_Rows": len(table),
        "Missing_Values": int(values.isna().sum()),
        "Duplicate_Values": int(
            values.dropna().duplicated().sum()
        ),
        "Unique_Values": int(values.nunique(dropna=True)),
    }

    if (
        result["Missing_Values"] == 0
        and result["Duplicate_Values"] == 0
    ):
        result["Validation_Status"] = "PASS"
    else:
        result["Validation_Status"] = "REVIEW"

    key_results.append(result)


# ============================================================
# 3. VALIDATE CANDIDATE KEYS
# ============================================================

print("\n1. CANDIDATE KEY VALIDATION")
print("-" * 65)

validate_candidate_key(
    "DimUser",
    "user_id",
    tables["DimUser"],
    "User dimension key"
)

validate_candidate_key(
    "FactSessions",
    "session_id",
    tables["FactSessions"],
    "Session candidate key"
)

validate_candidate_key(
    "FactFeatureEvents",
    "event_id",
    tables["FactFeatureEvents"],
    "Feature event candidate key"
)

validate_candidate_key(
    "FactDailyActivity",
    "combined_key",
    tables["FactDailyActivity"].assign(
        combined_key=(
            tables["FactDailyActivity"]["user_id"].astype(str)
            + "|"
            + tables["FactDailyActivity"]["activity_date"].astype(str)
        )
    ),
    "Daily activity composite key"
)

validate_candidate_key(
    "FactTaskActivity",
    "activity_id",
    tables["FactTaskActivity"],
    "Task activity candidate key"
)

print("\nCandidate key checks completed.")


# ============================================================
# 4. VALIDATE USER RELATIONSHIPS
# ============================================================

print("\n2. USER RELATIONSHIP VALIDATION")
print("-" * 65)

user_relationships = [
    ("R01", "FactSessions"),
    ("R02", "FactFeatureEvents"),
    ("R03", "FactDailyActivity"),
    ("R04", "FactTaskActivity"),
    ("R05", "FactMilestones"),
]

for relationship_id, child_table in user_relationships:
    validate_relationship(
        relationship_id,
        "DimUser",
        "user_id",
        child_table,
        "user_id"
    )


# ============================================================
# 5. VALIDATE SESSION RELATIONSHIPS
# ============================================================

print("\n3. SESSION RELATIONSHIP VALIDATION")
print("-" * 65)

session_relationships = [
    ("R06", "FactFeatureEvents"),
    ("R07", "FactTaskActivity"),
    ("R08", "FactMilestones"),
]

for relationship_id, child_table in session_relationships:
    validate_relationship(
        relationship_id,
        "FactSessions",
        "session_id",
        child_table,
        "session_id"
    )


# ============================================================
# 6. VALIDATE DATE RELATIONSHIPS
# ============================================================

print("\n4. DATE FIELD VALIDATION")
print("-" * 65)

date_columns = [
    ("R09", "FactDailyActivity", "activity_date"),
    ("R10", "FactFeatureEvents", "event_datetime"),
    ("R11", "FactTaskActivity", "task_viewed_at"),
    ("R12", "FactMilestones", "milestone_datetime"),
]

converted_dates = []

for relationship_id, table_name, column_name in date_columns:

    values = pd.to_datetime(
        tables[table_name][column_name],
        errors="coerce"
    )

    date_only = values.dt.normalize()

    missing_dates = int(date_only.isna().sum())

    valid_dates = date_only.dropna()

    if len(valid_dates) > 0:
        minimum_date = valid_dates.min()
        maximum_date = valid_dates.max()
        unique_dates = int(valid_dates.nunique())
    else:
        minimum_date = pd.NaT
        maximum_date = pd.NaT
        unique_dates = 0

    date_results.append({
        "Relationship_ID": relationship_id,
        "Table": table_name,
        "Source_Column": column_name,
        "Total_Rows": len(values),
        "Missing_or_Invalid_Dates": missing_dates,
        "Unique_Dates": unique_dates,
        "Minimum_Date": minimum_date,
        "Maximum_Date": maximum_date,
        "Validation_Status": (
            "PASS" if missing_dates == 0 else "REVIEW"
        )
    })

    if len(valid_dates) > 0:
        converted_dates.extend(valid_dates.tolist())

    print(
        f"{relationship_id}: {table_name}.{column_name} "
        f"| Missing dates: {missing_dates}"
    )


# Create a proposed calendar date range.
if converted_dates:

    all_dates = pd.Series(converted_dates)

    calendar = pd.DataFrame({
        "Date": pd.date_range(
            start=all_dates.min(),
            end=all_dates.max(),
            freq="D"
        )
    })

    calendar["Year"] = calendar["Date"].dt.year
    calendar["Month_Number"] = calendar["Date"].dt.month
    calendar["Month_Name"] = calendar["Date"].dt.strftime("%B")
    calendar["Quarter"] = (
        "Q" + calendar["Date"].dt.quarter.astype(str)
    )
    calendar["Year_Month"] = calendar["Date"].dt.strftime("%Y-%m")

else:
    calendar = pd.DataFrame()


# ============================================================
# 7. CREATE VALIDATION DATAFRAMES
# ============================================================

relationship_df = pd.DataFrame(relationship_results)
key_df = pd.DataFrame(key_results)
date_df = pd.DataFrame(date_results)


# ============================================================
# 8. CREATE VALIDATION SUMMARY
# ============================================================

summary = pd.DataFrame([
    ["Source Workbook", SOURCE_FILE.name],
    ["Tables Loaded", len(tables)],
    ["Proposed Relationships Checked", len(relationship_df)],
    [
        "Relationships Passed",
        int((relationship_df["Validation_Status"] == "PASS").sum())
    ],
    [
        "Relationships Requiring Review",
        int((relationship_df["Validation_Status"] == "REVIEW").sum())
    ],
    [
        "Relationships Failed",
        int((relationship_df["Validation_Status"] == "FAIL").sum())
    ],
    ["Candidate Keys Checked", len(key_df)],
    ["Date Relationships Checked", len(date_df)],
    ["Calendar Dates Generated", len(calendar)],
    [
        "Overall Result",
        (
            "REVIEW REQUIRED"
            if (
                (relationship_df["Validation_Status"] != "PASS").any()
                or (key_df["Validation_Status"] != "PASS").any()
                or (date_df["Validation_Status"] != "PASS").any()
            )
            else "ALL CHECKS PASSED"
        )
    ],
], columns=["Metric", "Value"])


# ============================================================
# 9. EXPORT EXCEL REPORT
# ============================================================

with pd.ExcelWriter(OUTPUT_FILE, engine="openpyxl") as writer:

    summary.to_excel(
        writer,
        sheet_name="Validation_Summary",
        index=False
    )

    relationship_df.to_excel(
        writer,
        sheet_name="Relationship_Results",
        index=False
    )

    key_df.to_excel(
        writer,
        sheet_name="Key_Validation",
        index=False
    )

    date_df.to_excel(
        writer,
        sheet_name="Date_Validation",
        index=False
    )

    calendar.to_excel(
        writer,
        sheet_name="Proposed_DimDate",
        index=False
    )


# ============================================================
# 10. FINAL TERMINAL SUMMARY
# ============================================================

print("\n" + "=" * 65)
print("VALIDATION SUMMARY")
print("=" * 65)

print(
    relationship_df["Validation_Status"]
    .value_counts()
    .to_string()
)

print("\nCANDIDATE KEY STATUS")
print(
    key_df["Validation_Status"]
    .value_counts()
    .to_string()
)

print("\nDATE VALIDATION STATUS")
print(
    date_df["Validation_Status"]
    .value_counts()
    .to_string()
)

print("\nOUTPUT FILE")
print(OUTPUT_FILE)

print("\nDATA MODEL RELATIONSHIP VALIDATION COMPLETED")
print("=" * 65)
