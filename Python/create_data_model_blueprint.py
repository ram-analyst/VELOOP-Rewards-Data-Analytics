
from pathlib import Path
import pandas as pd

PROJECT_DIR = Path(__file__).resolve().parent.parent

OUTPUT_DIR = PROJECT_DIR / "Data_Model"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_FILE = OUTPUT_DIR / "VELOOP_Data_Model_Blueprint.xlsx"


# --------------------------------------------------
# 1. TABLE INVENTORY
# --------------------------------------------------

tables = [
    [
        "DimUser",
        "01_Users_1000",
        "VELOOP_Simulated_User_Behavior_1000.xlsx",
        "Dimension",
        "User profile and acquisition information",
        "user_id",
        "Confirmed source table; 1,000 users"
    ],
    [
        "FactSessions",
        "02_Sessions",
        "VELOOP_Simulated_User_Behavior_1000.xlsx",
        "Fact",
        "User session activity",
        "session_id",
        "7,913 records; verify session key uniqueness"
    ],
    [
        "FactFeatureEvents",
        "03_Feature_Events",
        "VELOOP_Simulated_User_Behavior_1000.xlsx",
        "Fact",
        "Feature-level event tracking",
        "event_id",
        "35,704 records; event_id is unique"
    ],
    [
        "FactDailyActivity",
        "04_Daily_Activity",
        "VELOOP_Simulated_User_Behavior_1000.xlsx",
        "Fact",
        "Daily user activity and engagement",
        "user_id + activity_date",
        "6,667 daily activity records"
    ],
    [
        "FactTaskActivity",
        "05_Task_Activity",
        "VELOOP_Simulated_User_Behavior_1000.xlsx",
        "Fact",
        "Task views, starts, completion and status",
        "activity_id",
        "9,846 task activity records"
    ],
    [
        "FactMilestones",
        "06_Milestones",
        "VELOOP_Simulated_User_Behavior_1000.xlsx",
        "Fact",
        "User milestones and source events",
        "No confirmed unique key",
        "4,799 records; 40 missing session IDs"
    ],
    [
        "FeatureUsageSummary",
        "07_Feature_Usage",
        "VELOOP_Simulated_User_Behavior_1000.xlsx",
        "Summary",
        "Pre-aggregated feature usage",
        "feature_name",
        "15 feature summary records; do not treat as event-level fact"
    ],
    [
        "DataDictionary",
        "08_Data_Dictionary",
        "VELOOP_Simulated_User_Behavior_1000.xlsx",
        "Reference",
        "Source field definitions",
        "dataset + field_name",
        "Use to verify business definitions"
    ],
    [
        "EventQualityAudit",
        "10_Event_Data_Quality_Audit",
        "VELOOP_Simulated_User_Behavior_1000.xlsx",
        "Audit",
        "Event data quality review",
        "event_id",
        "Contains 10 exact duplicate rows in raw audit sheet"
    ],
    [
        "DimDate",
        "Power BI calculated table",
        "Created in Power BI",
        "Dimension",
        "Calendar dates for time-based analysis",
        "Date",
        "Proposed; create after date fields are validated"
    ],
]

tables_df = pd.DataFrame(
    tables,
    columns=[
        "Model_Table_Name",
        "Source_Table",
        "Source_Workbook",
        "Table_Type",
        "Purpose",
        "Candidate_Key",
        "Validation_Status"
    ]
)


# --------------------------------------------------
# 2. FIELD INVENTORY
# Only include fields confirmed in the project work.
# --------------------------------------------------

fields = []

def add_fields(table_name, field_names, key_field=None):
    for field_name in field_names:
        if field_name == key_field:
            role = "Candidate Key"
        elif field_name in ["user_id", "session_id"]:
            role = "Relationship Field"
        else:
            role = "Data / Measure Field"

        fields.append([
            table_name,
            field_name,
            role,
            "Confirmed field name"
        ])


add_fields(
    "DimUser",
    [
        "user_id",
        "full_name",
        "email",
        "age",
        "gender",
        "state",
        "city",
        "registration_datetime",
        "acquisition_source",
        "referral_source_detail",
        "primary_device",
        "platform",
        "account_status",
        "verification_status",
        "onboarding_status",
        "referral_code"
    ],
    "user_id"
)

add_fields(
    "FactFeatureEvents",
    [
        "event_id",
        "user_id",
        "session_id",
        "event_datetime",
        "feature_name",
        "event_name",
        "event_status",
        "device",
        "platform",
        "acquisition_source",
        "sequence_number",
        "reward_related_flag",
        "xp_related_flag"
    ],
    "event_id"
)

add_fields(
    "FactDailyActivity",
    [
        "user_id",
        "activity_date",
        "session_count",
        "session_duration_minutes",
        "event_count",
        "feature_count",
        "task_count",
        "completed_task_count",
        "reward_activity_count",
        "xp_activity_count",
        "streak_activity",
        "daily_reward_claimed",
        "mission_activity",
        "spin_activity",
        "referral_activity",
        "wallet_activity",
        "active_flag"
    ]
)

add_fields(
    "FactTaskActivity",
    [
        "activity_id",
        "user_id",
        "task_id",
        "task_category",
        "task_viewed_at",
        "task_started_at",
        "task_completed_at",
        "task_status",
        "failure_reason",
        "reward_status",
        "device",
        "session_id"
    ],
    "activity_id"
)

add_fields(
    "FactMilestones",
    [
        "user_id",
        "milestone_type",
        "milestone_datetime",
        "milestone_value",
        "source_event",
        "session_id"
    ]
)

fields_df = pd.DataFrame(
    fields,
    columns=[
        "Model_Table_Name",
        "Field_Name",
        "Field_Role",
        "Field_Status"
    ]
)


# --------------------------------------------------
# 3. PROPOSED RELATIONSHIPS
# --------------------------------------------------

relationships = [
    [
        "R01",
        "DimUser",
        "user_id",
        "FactSessions",
        "user_id",
        "One-to-Many",
        "Single",
        "Proposed - validate",
        "Confirm user_id is present and unique in DimUser and session user IDs match."
    ],
    [
        "R02",
        "DimUser",
        "user_id",
        "FactFeatureEvents",
        "user_id",
        "One-to-Many",
        "Single",
        "Proposed - validate",
        "Confirm all event user IDs exist in DimUser."
    ],
    [
        "R03",
        "DimUser",
        "user_id",
        "FactDailyActivity",
        "user_id",
        "One-to-Many",
        "Single",
        "Proposed - validate",
        "Confirm user_id uniqueness on the dimension side."
    ],
    [
        "R04",
        "DimUser",
        "user_id",
        "FactTaskActivity",
        "user_id",
        "One-to-Many",
        "Single",
        "Proposed - validate",
        "Confirm all task user IDs exist in DimUser."
    ],
    [
        "R05",
        "DimUser",
        "user_id",
        "FactMilestones",
        "user_id",
        "One-to-Many",
        "Single",
        "Proposed - validate",
        "Confirm all milestone user IDs exist in DimUser."
    ],
    [
        "R06",
        "FactSessions",
        "session_id",
        "FactFeatureEvents",
        "session_id",
        "One-to-Many",
        "Single",
        "Proposed - validate",
        "Confirm session_id uniqueness in sessions and matching event session IDs."
    ],
    [
        "R07",
        "FactSessions",
        "session_id",
        "FactTaskActivity",
        "session_id",
        "One-to-Many",
        "Single",
        "Proposed - validate",
        "Check session key uniqueness and missing task session IDs."
    ],
    [
        "R08",
        "FactSessions",
        "session_id",
        "FactMilestones",
        "session_id",
        "One-to-Many",
        "Single",
        "Proposed - validate",
        "40 milestone records have missing session IDs; investigate before finalising."
    ],
    [
        "R09",
        "DimDate",
        "Date",
        "FactDailyActivity",
        "activity_date",
        "One-to-Many",
        "Single",
        "Proposed - validate",
        "Create and validate a date-only calendar relationship."
    ],
    [
        "R10",
        "DimDate",
        "Date",
        "FactFeatureEvents",
        "Event Date",
        "One-to-Many",
        "Single",
        "Proposed - validate",
        "Create a date-only column from event_datetime."
    ],
    [
        "R11",
        "DimDate",
        "Date",
        "FactTaskActivity",
        "Task Viewed Date",
        "One-to-Many",
        "Single",
        "Proposed - validate",
        "Create date-only columns from task timestamps; use inactive relationships for alternate task dates where needed."
    ],
    [
        "R12",
        "DimDate",
        "Date",
        "FactMilestones",
        "Milestone Date",
        "One-to-Many",
        "Single",
        "Proposed - validate",
        "Create a date-only column from milestone_datetime."
    ],
]

relationships_df = pd.DataFrame(
    relationships,
    columns=[
        "Relationship_ID",
        "From_Table",
        "From_Column",
        "To_Table",
        "To_Column",
        "Cardinality",
        "Filter_Direction",
        "Status",
        "Validation_Requirement"
    ]
)


# --------------------------------------------------
# 4. DATA MODEL RULES
# --------------------------------------------------

rules = [
    [
        "M01",
        "User dimension",
        "user_id must be unique and non-null.",
        "Required"
    ],
    [
        "M02",
        "Event fact",
        "event_id must be unique and non-null.",
        "Validated in cleaned event data"
    ],
    [
        "M03",
        "Session fact",
        "session_id must be checked for uniqueness before creating relationships.",
        "Pending"
    ],
    [
        "M04",
        "Daily activity",
        "Check whether user_id + activity_date is unique.",
        "Pending"
    ],
    [
        "M05",
        "Task fact",
        "Check activity_id uniqueness and non-null values.",
        "Pending"
    ],
    [
        "M06",
        "Milestone fact",
        "Do not assume a unique key without validating the source.",
        "Required"
    ],
    [
        "M07",
        "Date dimension",
        "Date must contain one unique row per calendar date.",
        "Required"
    ],
    [
        "M08",
        "Relationship direction",
        "Prefer single-direction filtering from dimensions to facts.",
        "Recommended"
    ],
    [
        "M09",
        "Many-to-many relationships",
        "Avoid unless a documented business requirement justifies them.",
        "Recommended"
    ],
    [
        "M10",
        "Raw data",
        "Never overwrite the supplied raw workbooks.",
        "Required"
    ],
    [
        "M11",
        "Summary table",
        "Do not connect FeatureUsageSummary as another event-level fact table.",
        "Required"
    ],
    [
        "M12",
        "Source consistency",
        "Do not combine the separately cleaned user workbook with this behaviour model until source differences are reconciled.",
        "Required"
    ],
]

rules_df = pd.DataFrame(
    rules,
    columns=[
        "Rule_ID",
        "Area",
        "Rule_or_Validation",
        "Priority"
    ]
)


# --------------------------------------------------
# 5. DATA MODEL LIMITATIONS
# --------------------------------------------------

limitations = [
    [
        "L01",
        "Simulated data",
        "The supplied user and behaviour datasets are simulated, not actual VELOOP business performance."
    ],
    [
        "L02",
        "Session relationships",
        "Session key uniqueness and referential integrity must be checked before activating relationships."
    ],
    [
        "L03",
        "Date fields",
        "Date-only columns may be required for relationships to the calendar table."
    ],
    [
        "L04",
        "Milestones",
        "40 milestone records have missing session IDs. Do not invent session IDs."
    ],
    [
        "L05",
        "Daily activity grain",
        "Confirm whether one record represents one user per calendar day before using user_id + activity_date as a composite key."
    ],
    [
        "L06",
        "Wallet",
        "Wallet views and daily wallet activity are available, but transaction-level balances and amounts are not."
    ],
    [
        "L07",
        "Withdrawals",
        "Withdrawal transaction and payout records are not present in the supplied behaviour workbook."
    ],
    [
        "L08",
        "User source mismatch",
        "The separate VELoop_Rewards_Data_01.xlsx user workbook has different acquisition counts. Reconcile before combining."
    ],
    [
        "L09",
        "Feature usage",
        "FeatureUsageSummary is pre-aggregated and should not be added to event totals without checking for double counting."
    ],
    [
        "L10",
        "Date roles",
        "Task activity contains multiple timestamps. Choose the correct date relationship for each report measure."
    ],
]

limitations_df = pd.DataFrame(
    limitations,
    columns=[
        "Limitation_ID",
        "Area",
        "Limitation"
    ]
)


# --------------------------------------------------
# 6. EXPORT WORKBOOK
# --------------------------------------------------

with pd.ExcelWriter(OUTPUT_FILE, engine="openpyxl") as writer:
    tables_df.to_excel(
        writer,
        sheet_name="Table_Inventory",
        index=False
    )

    fields_df.to_excel(
        writer,
        sheet_name="Field_Inventory",
        index=False
    )

    relationships_df.to_excel(
        writer,
        sheet_name="Relationships",
        index=False
    )

    rules_df.to_excel(
        writer,
        sheet_name="Model_Rules",
        index=False
    )

    limitations_df.to_excel(
        writer,
        sheet_name="Data_Limitations",
        index=False
    )


# --------------------------------------------------
# 7. TERMINAL SUMMARY
# --------------------------------------------------

print("=" * 60)
print("VELOOP DATA MODEL BLUEPRINT")
print("=" * 60)

print(f"Tables documented: {len(tables_df)}")
print(f"Confirmed fields documented: {len(fields_df)}")
print(f"Proposed relationships: {len(relationships_df)}")
print(f"Data model rules: {len(rules_df)}")
print(f"Data limitations: {len(limitations_df)}")

print("\nTABLES BY TYPE")
print(tables_df["Table_Type"].value_counts().to_string())

print("\nRELATIONSHIP STATUS")
print(relationships_df["Status"].value_counts().to_string())

print("\nOUTPUT FILE")
print(OUTPUT_FILE)

print("\nDATA MODEL BLUEPRINT CREATED SUCCESSFULLY")
print("=" * 60)
