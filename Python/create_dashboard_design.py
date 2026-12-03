from pathlib import Path
import pandas as pd

PROJECT_DIR = Path(__file__).resolve().parent.parent

OUTPUT_DIR = (
    PROJECT_DIR
    / "Dashboard_Blueprint"
    / "Dashboard_Design"
)

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_FILE = OUTPUT_DIR / "VELOOP_PowerBI_Dashboard_Design.xlsx"


# --------------------------------------------------
# 1. DASHBOARD VISUAL DESIGN
# --------------------------------------------------

design = [
    # Page 1
    ["Page 1", "Executive Overview", 1, "Registered Users",
     "Card", "Top Row", "Total registered users", "No"],
    ["Page 1", "Executive Overview", 2, "Daily Active Users",
     "Card", "Top Row", "Active users by selected date", "No"],
    ["Page 1", "Executive Overview", 3, "Total Feature Events",
     "Card", "Top Row", "Total recorded feature events", "No"],
    ["Page 1", "Executive Overview", 4, "Completed Tasks",
     "Card", "Top Row", "Total completed task records", "No"],
    ["Page 1", "Executive Overview", 5, "User Activity Trend",
     "Line Chart", "Middle Left", "Activity over time", "Yes"],
    ["Page 1", "Executive Overview", 6, "Acquisition Source",
     "Donut Chart", "Middle Right", "Users by acquisition source", "Yes"],
    ["Page 1", "Executive Overview", 7, "Feature Usage",
     "Bar Chart", "Bottom", "Events by product feature", "Yes"],

    # Page 2
    ["Page 2", "User Analytics", 1, "Users by Age Group",
     "Column Chart", "Top Left", "Registered users by age segment", "Yes"],
    ["Page 2", "User Analytics", 2, "Users by Gender",
     "Donut Chart", "Top Right", "Gender distribution", "Yes"],
    ["Page 2", "User Analytics", 3, "Users by State",
     "Bar Chart", "Middle Left", "Registered users by state", "Yes"],
    ["Page 2", "User Analytics", 4, "Users by Device",
     "Donut Chart", "Middle Right", "Primary device distribution", "Yes"],
    ["Page 2", "User Analytics", 5, "Onboarding Status",
     "Stacked Bar Chart", "Bottom Left", "Users by onboarding status", "Yes"],
    ["Page 2", "User Analytics", 6, "Email Verification",
     "Donut Chart", "Bottom Right", "Verification status distribution", "Yes"],

    # Page 3
    ["Page 3", "Engagement Analytics", 1, "Total Sessions",
     "Card", "Top Row", "Total recorded sessions", "No"],
    ["Page 3", "Engagement Analytics", 2, "Average Session Duration",
     "Card", "Top Row", "Average duration in seconds", "No"],
    ["Page 3", "Engagement Analytics", 3, "Average Sessions per User",
     "Card", "Top Row", "Average sessions per user", "No"],
    ["Page 3", "Engagement Analytics", 4, "Daily Active Users Trend",
     "Line Chart", "Middle", "Daily active users over time", "Yes"],
    ["Page 3", "Engagement Analytics", 5, "Session Status",
     "Donut Chart", "Bottom Left", "Sessions by recorded status", "Yes"],
    ["Page 3", "Engagement Analytics", 6, "User Activity Frequency",
     "Column Chart", "Bottom Right", "Users grouped by active days", "Yes"],

    # Page 4
    ["Page 4", "Feature Performance", 1, "Feature Events",
     "Card", "Top Row", "Total feature events", "No"],
    ["Page 4", "Feature Performance", 2, "Successful Events",
     "Card", "Top Row", "Events with Success status", "No"],
    ["Page 4", "Feature Performance", 3, "Abandoned Events",
     "Card", "Top Row", "Events with Abandoned status", "No"],
    ["Page 4", "Feature Performance", 4, "Failed Events",
     "Card", "Top Row", "Events with Failed status", "No"],
    ["Page 4", "Feature Performance", 5, "Events by Feature",
     "Bar Chart", "Middle", "Event volume by feature", "Yes"],
    ["Page 4", "Feature Performance", 6, "Event Status by Feature",
     "Stacked Bar Chart", "Bottom", "Status distribution by feature", "Yes"],

    # Page 5
    ["Page 5", "Rewards and Tasks", 1, "Reward-related Events",
     "Card", "Top Row", "Events marked reward-related", "No"],
    ["Page 5", "Rewards and Tasks", 2, "XP-related Events",
     "Card", "Top Row", "Events marked XP-related", "No"],
    ["Page 5", "Rewards and Tasks", 3, "Completed Tasks",
     "Card", "Top Row", "Completed task records", "No"],
    ["Page 5", "Rewards and Tasks", 4, "Task Status Distribution",
     "Donut Chart", "Middle Left", "Task records by status", "Yes"],
    ["Page 5", "Rewards and Tasks", 5, "Task Category Performance",
     "Bar Chart", "Middle Right", "Completion rate by task category", "Yes"],
    ["Page 5", "Rewards and Tasks", 6, "Task Failure Reasons",
     "Bar Chart", "Bottom", "Recorded reasons for failed tasks", "Yes"],

    # Page 6
    ["Page 6", "Referral and Wallet", 1, "Referral Events",
     "Card", "Top Row", "Total referral events", "No"],
    ["Page 6", "Referral and Wallet", 2, "Users Viewing Wallet",
     "Card", "Top Row", "Unique users with wallet view events", "No"],
    ["Page 6", "Referral and Wallet", 3, "Referral Event Types",
     "Column Chart", "Middle Left", "Page views, created and shared events", "Yes"],
    ["Page 6", "Referral and Wallet", 4, "Referral Acquisition Source",
     "Bar Chart", "Middle Right", "Users by acquisition source", "Yes"],
    ["Page 6", "Referral and Wallet", 5, "Daily Wallet Activity",
     "Line Chart", "Bottom", "Daily records with wallet activity", "Yes"],

    # Page 7
    ["Page 7", "Data Quality and Coverage", 1, "Data Quality Issues",
     "Card", "Top Row", "Count of documented data quality issues", "No"],
    ["Page 7", "Data Quality and Coverage", 2, "Duplicate Records Removed",
     "Card", "Top Row", "Exact duplicate records removed in cleaned copies", "No"],
    ["Page 7", "Data Quality and Coverage", 3, "Missing Values by Dataset",
     "Bar Chart", "Middle Left", "Missing cell counts by dataset", "Yes"],
    ["Page 7", "Data Quality and Coverage", 4, "Data Quality Issue Register",
     "Table", "Middle Right", "Issue, investigation and action", "Yes"],
    ["Page 7", "Data Quality and Coverage", 5, "Unavailable Data",
     "Table", "Bottom", "Business metrics requiring additional source data", "No"],
]

design_df = pd.DataFrame(
    design,
    columns=[
        "Page_ID",
        "Dashboard_Page",
        "Visual_Order",
        "Visual_Name",
        "Visual_Type",
        "Suggested_Position",
        "Purpose",
        "Cross_Filter_Expected"
    ]
)


# --------------------------------------------------
# 2. SLICER DESIGN
# --------------------------------------------------

slicers = [
    ["S01", "Executive Overview", "Activity Date",
     "Date range", "Daily Activity", "Yes"],
    ["S02", "Executive Overview", "Acquisition Source",
     "Dropdown", "Users", "Yes"],
    ["S03", "User Analytics", "State",
     "Dropdown", "Users", "Yes"],
    ["S04", "User Analytics", "Primary Device",
     "Dropdown", "Users", "Yes"],
    ["S05", "User Analytics", "Age Group",
     "Dropdown", "Users", "Yes"],
    ["S06", "Engagement Analytics", "Activity Date",
     "Date range", "Daily Activity", "Yes"],
    ["S07", "Feature Performance", "Feature Name",
     "Dropdown", "Feature Events", "Yes"],
    ["S08", "Feature Performance", "Event Status",
     "Dropdown", "Feature Events", "Yes"],
    ["S09", "Rewards and Tasks", "Task Category",
     "Dropdown", "Task Activity", "Yes"],
    ["S10", "Rewards and Tasks", "Task Status",
     "Dropdown", "Task Activity", "Yes"],
    ["S11", "Referral and Wallet", "Activity Date",
     "Date range", "Referral / Wallet Events", "Yes"],
    ["S12", "Data Quality and Coverage", "Dataset",
     "Dropdown", "Data Quality Audit", "Yes"],
]

slicers_df = pd.DataFrame(
    slicers,
    columns=[
        "Slicer_ID",
        "Dashboard_Page",
        "Slicer_Name",
        "Control_Type",
        "Data_Source",
        "Required"
    ]
)


# --------------------------------------------------
# 3. INTERACTION DESIGN
# --------------------------------------------------

interactions = [
    ["I01", "Executive Overview", "Date slicer",
     "Filter date-based visuals on the page"],
    ["I02", "Executive Overview", "Acquisition source selection",
     "Filter related user and activity visuals where relationships permit"],
    ["I03", "User Analytics", "Select a state",
     "Highlight or filter related user visuals"],
    ["I04", "User Analytics", "Select a device",
     "Filter user segmentation visuals"],
    ["I05", "Engagement Analytics", "Select an activity date",
     "Filter daily engagement visuals"],
    ["I06", "Feature Performance", "Select a feature",
     "Filter event status and feature performance visuals"],
    ["I07", "Feature Performance", "Select an event status",
     "Filter related feature event visuals"],
    ["I08", "Rewards and Tasks", "Select a task category",
     "Filter task status and completion visuals"],
    ["I09", "Referral and Wallet", "Select a referral event type",
     "Filter referral event visuals"],
    ["I10", "Data Quality and Coverage", "Select a dataset",
     "Filter related data quality records"],
]

interactions_df = pd.DataFrame(
    interactions,
    columns=[
        "Interaction_ID",
        "Dashboard_Page",
        "User_Action",
        "Expected_Behaviour"
    ]
)


# --------------------------------------------------
# 4. IMPORTANT DESIGN NOTES
# --------------------------------------------------

notes = [
    ["N01", "Data status",
     "All supplied user and behavior datasets are simulated."],
    ["N02", "Source selection",
     "Document the chosen user dataset. Do not combine different user workbooks without reconciliation."],
    ["N03", "Wallet",
     "Display wallet engagement only. Transaction and balance data are unavailable."],
    ["N04", "Withdrawals",
     "Do not create withdrawal charts until transaction-level data is supplied."],
    ["N05", "Retention",
     "Label repeat activity accurately. Do not label it D1, D7 or D30 cohort retention."],
    ["N06", "Feature status",
     "Started, Success, Abandoned and Failed are distinct event statuses."],
    ["N07", "Feature tracking",
     "View-only events do not prove that a feature failed."],
    ["N08", "Data quality",
     "Keep raw files unchanged. Use separately cleaned datasets."],
    ["N09", "Relationships",
     "Validate model relationships before enabling cross-filter interactions."],
    ["N10", "KPI definitions",
     "Use approved definitions from the KPI Catalogue."],
]

notes_df = pd.DataFrame(
    notes,
    columns=["Note_ID", "Area", "Design_Note"]
)


# --------------------------------------------------
# 5. EXPORT EXCEL WORKBOOK
# --------------------------------------------------

with pd.ExcelWriter(OUTPUT_FILE, engine="openpyxl") as writer:
    design_df.to_excel(
        writer,
        sheet_name="Visual_Design",
        index=False
    )

    slicers_df.to_excel(
        writer,
        sheet_name="Slicer_Design",
        index=False
    )

    interactions_df.to_excel(
        writer,
        sheet_name="Interactions",
        index=False
    )

    notes_df.to_excel(
        writer,
        sheet_name="Design_Notes",
        index=False
    )


# --------------------------------------------------
# 6. TERMINAL SUMMARY
# --------------------------------------------------

print("=" * 60)
print("VELOOP POWER BI DASHBOARD DESIGN")
print("=" * 60)

print(f"Dashboard visuals: {len(design_df)}")
print(f"Dashboard slicers: {len(slicers_df)}")
print(f"Interaction requirements: {len(interactions_df)}")
print(f"Design notes: {len(notes_df)}")

print("\nVISUALS BY DASHBOARD PAGE")
print(
    design_df.groupby("Dashboard_Page")["Visual_Name"]
    .count()
    .to_string()
)

print("\nOUTPUT FILE")
print(OUTPUT_FILE)

print("\nDASHBOARD DESIGN CREATED SUCCESSFULLY")
print("=" * 60)