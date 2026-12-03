from pathlib import Path
import pandas as pd

PROJECT_DIR = Path(__file__).resolve().parent.parent
OUTPUT_DIR = PROJECT_DIR / "Dashboard_Blueprint" / "Dashboard_Requirements"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

output_file = OUTPUT_DIR / "VELOOP_Dashboard_Requirements.xlsx"

requirements = [
    ["DB01", "Executive Overview", "Registered Users",
     "Total registered users", "User", "Card", "Available in simulated data"],
    ["DB02", "Executive Overview", "Daily Active Users",
     "Users active on each day", "Engagement", "Line Chart", "Available in simulated data"],
    ["DB03", "Executive Overview", "Total Feature Events",
     "Total recorded feature events", "Engagement", "Card", "Available in simulated data"],
    ["DB04", "Executive Overview", "Task Completion Rate",
     "Completed task records divided by records with a recorded start timestamp", "Engagement", "Gauge / KPI", "Available in simulated data; use corrected KPI011 definition"],
    ["DB05", "User Analytics", "User Acquisition by Source",
     "Registered users grouped by acquisition source", "User", "Bar Chart", "Available in simulated data"],
    ["DB06", "User Analytics", "User Segmentation",
     "Users grouped by age, gender, device and account status", "User", "Donut / Bar Charts", "Available in simulated data"],
    ["DB07", "User Analytics", "Onboarding Status",
     "Users grouped by onboarding status", "User", "Donut Chart", "Available in simulated data"],
    ["DB08", "Engagement", "Sessions by Date",
     "Recorded sessions over time", "Engagement", "Line Chart", "Available in simulated data"],
    ["DB09", "Engagement", "Feature Usage",
     "Users and events by product feature", "Engagement", "Bar Chart", "Available in simulated data"],
    ["DB10", "Engagement", "User Retention",
     "Users grouped by number of active days", "Engagement", "Column Chart", "Available in simulated data; repeat activity, not cohort retention"],
    ["DB11", "Feature Performance", "Feature Event Status",
     "Started, Success, Abandoned and Failed event counts", "Engagement", "Stacked Bar Chart", "Available in simulated data"],
    ["DB12", "Feature Performance", "Feature Success Rate",
     "Success events divided by total events for each feature", "Engagement", "Bar Chart", "Available in simulated data; interpret tracking limitations"],
    ["DB13", "Rewards & XP", "Reward-related Events",
     "Count of events marked reward-related", "Rewards", "Card / Bar Chart", "Available in simulated data; not reward amounts"],
    ["DB14", "Rewards & XP", "XP-related Events",
     "Count of events marked XP-related", "Rewards", "Card / Bar Chart", "Available in simulated data; not XP balances"],
    ["DB15", "Task Analytics", "Task Status Distribution",
     "Completed, Abandoned, Failed and Pending task records", "Engagement", "Donut Chart", "Available in simulated data"],
    ["DB16", "Task Analytics", "Task Completion by Category",
     "Task completion rate grouped by task category", "Engagement", "Bar Chart", "Available in simulated data"],
    ["DB17", "Referral Analytics", "Referral Event Activity",
     "Referral page views, created events and shared events", "Referral", "Column Chart", "Available in simulated data; event counts only"],
    ["DB18", "Wallet Analytics", "Wallet Engagement",
     "Users and daily records with wallet activity", "Wallet", "Card / Bar Chart", "Available in simulated data; no transaction data"],
    ["DB19", "Data Quality", "Data Quality Issues",
     "Missing values, duplicate records and investigated issues", "Support/Content", "Table / Cards", "Use data quality audit reports"],
    ["DB20", "Data Coverage", "Unavailable Business KPIs",
     "Wallet balances, withdrawal amounts, payout success and other unavailable metrics", "Wallet / Withdrawals", "Information Table", "Proposed - requires additional source data"],
]

requirements_df = pd.DataFrame(
    requirements,
    columns=[
        "Requirement_ID",
        "Dashboard_Page",
        "Metric_Name",
        "Business_Requirement",
        "KPI_Category",
        "Recommended_Visual",
        "Data_Availability"
    ]
)

dashboard_pages = [
    ["Page 1", "Executive Overview", "High-level business performance"],
    ["Page 2", "User Analytics", "Acquisition, demographics and onboarding"],
    ["Page 3", "Engagement Analytics", "Sessions, activity and retention"],
    ["Page 4", "Feature Performance", "Feature usage and event outcomes"],
    ["Page 5", "Rewards and Tasks", "Reward activity, XP and task performance"],
    ["Page 6", "Referral and Wallet", "Referral engagement and wallet views"],
    ["Page 7", "Data Quality and Coverage", "Data reliability and missing business data"],
]

pages_df = pd.DataFrame(
    dashboard_pages,
    columns=["Page_ID", "Dashboard_Page", "Purpose"]
)

limitations = [
    ["L01", "Simulated data", "All supplied user and behavior data is simulated; do not present results as actual company performance."],
    ["L02", "Wallet transactions", "No wallet balances, transaction amounts or transaction-level records are supplied."],
    ["L03", "Withdrawals", "No withdrawal transaction records or payout amounts are supplied."],
    ["L04", "Referral tracking", "Referral event counts are available, but referral conversion and attribution rules need confirmation."],
    ["L05", "Feature events", "View-only events for Wallet, Leaderboard and Exchange Center must not be interpreted as failed outcomes."],
    ["L06", "Retention", "Repeat activity is available; formal D1, D7 and D30 cohort retention requires a defined cohort methodology."],
    ["L07", "Data sources", "The two supplied user datasets have different acquisition counts; dashboard source selection must be documented."],
    ["L08", "Reward and XP", "Reward-related and XP-related event counts are available, but actual reward amounts and XP balances are not."],
]

limitations_df = pd.DataFrame(
    limitations,
    columns=["Limitation_ID", "Area", "Limitation_and_Required_Action"]
)

with pd.ExcelWriter(output_file, engine="openpyxl") as writer:
    requirements_df.to_excel(writer, sheet_name="Dashboard_Requirements", index=False)
    pages_df.to_excel(writer, sheet_name="Dashboard_Pages", index=False)
    limitations_df.to_excel(writer, sheet_name="Data_Limitations", index=False)

print("=" * 60)
print("VELOOP DASHBOARD REQUIREMENTS")
print("=" * 60)
print(f"Total dashboard requirements: {len(requirements_df)}")
print(f"Dashboard pages planned: {len(pages_df)}")
print(f"Data limitations documented: {len(limitations_df)}")
print("\nOUTPUT FILE")
print(output_file)
print("\nDASHBOARD REQUIREMENTS CREATED SUCCESSFULLY")
print("=" * 60)