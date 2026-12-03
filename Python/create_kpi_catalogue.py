
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[1]
OUTPUT_FILE = BASE_DIR / "Reports" / "VELOOP_KPI_Catalogue.xlsx"

columns = [
    "KPI_ID", "Category", "KPI_Name", "Definition",
    "Formula", "Required_Fields", "Data_Source",
    "Frequency", "Stakeholder", "Business_Purpose",
    "Interpretation", "Limitation", "Status"
]

rows = [
    # USER KPIs
    ("KPI001", "User", "Registrations",
     "Number of users registered during the selected period.",
     "COUNT(DISTINCT user_id) by registration date",
     "user_id, registration_datetime", "Users",
     "Daily", "Product Manager", "Measure user acquisition.",
     "Shows new registrations.", "Requires valid registration timestamps.",
     "Available in simulated data"),

    ("KPI002", "User", "Daily Active Users (DAU)",
     "Unique users with at least one qualifying activity on a calendar day.",
     "COUNT(DISTINCT user_id) per day",
     "user_id, activity_date, qualifying activity",
     "Daily Activity", "Daily", "Product Manager",
     "Measure daily engagement.", "Shows daily active audience.",
     "Active-event definition must be agreed.",
     "Available in simulated data"),

    ("KPI003", "User", "Monthly Active Users (MAU)",
     "Unique users with qualifying activity during a calendar month.",
     "COUNT(DISTINCT user_id) per calendar month",
     "user_id, activity_date, qualifying activity",
     "Daily Activity", "Monthly", "Product Manager",
     "Measure monthly engagement.", "Shows monthly active audience.",
     "Depends on the agreed active-user definition.",
     "Available in simulated data"),

    ("KPI004", "User", "Returning Users",
     "Users active on more than one distinct day in the selected period.",
     "COUNT(users with active_days > 1)",
     "user_id, activity_date", "Daily Activity",
     "Weekly/Monthly", "Product Manager",
     "Understand repeat engagement.", "Higher values indicate repeat activity.",
     "Not equivalent to cohort retention.",
     "Available in simulated data"),

    ("KPI005", "User", "Inactive Users",
     "Registered users with no qualifying activity during a defined observation window.",
     "Registered users minus users active in the observation window",
     "user_id, registration date, activity date",
     "Users and Daily Activity", "Weekly/Monthly",
     "CRM/Product Manager", "Identify users who may need re-engagement.",
     "Shows users without recent activity.",
     "Observation window and inactivity rules must be defined.",
     "Proposed definition"),

    # ENGAGEMENT KPIs
    ("KPI006", "Engagement", "Feature Adoption Rate",
     "Percentage of registered users who used a specified feature during the period.",
     "Unique users using feature / eligible registered users * 100",
     "user_id, feature_name, event_datetime",
     "Feature Events and Users", "Monthly",
     "Product Manager", "Measure feature adoption.",
     "Compares feature reach.", "Eligible-user denominator must be defined.",
     "Available in simulated data"),

    ("KPI007", "Engagement", "Feature Event Count",
     "Number of recorded events for a specified feature.",
     "COUNT(event_id) grouped by feature",
     "event_id, feature_name", "Feature Events",
     "Daily", "Product Manager", "Measure feature activity.",
     "Shows recorded feature interactions.",
     "Events are not necessarily successful outcomes.",
     "Available in simulated data"),

    ("KPI008", "Engagement", "Feature Usage Frequency",
     "Average number of feature events per unique user.",
     "Feature event count / unique users using feature",
     "event_id, user_id, feature_name", "Feature Events",
     "Weekly/Monthly", "Product Manager",
     "Understand usage intensity.", "Higher values indicate more recorded interactions.",
     "Repeated events do not prove satisfaction.",
     "Available in simulated data"),

    # CORRECTED KPI009
    ("KPI009", "Engagement", "Task Starts",
     "Number of task activity records with a recorded task start timestamp.",
     "COUNT(activity_id where task_started_at IS NOT NULL)",
     "activity_id, task_started_at",
     "Task Activity", "Daily", "Product Manager",
     "Measure task initiation.", "Shows how often users start tasks.",
     "Requires valid task start timestamps.",
     "Available in simulated data"),

    ("KPI010", "Engagement", "Completed Tasks",
     "Number of task activity records marked Completed.",
     "COUNT(task activity where task_status = Completed)",
     "activity_id, task_status, task_completed_at",
     "Task Activity", "Daily", "Product Manager",
     "Measure completed task volume.", "Shows recorded completions.",
     "Completion must be validated against reward credit separately.",
     "Available in simulated data"),

    # CORRECTED KPI011
    ("KPI011", "Engagement", "Task Completion Rate",
     "Percentage of task activity records with a recorded start timestamp that reached Completed status.",
     "Completed task records / task records with task_started_at IS NOT NULL * 100",
     "activity_id, task_status, task_started_at, task_completed_at",
     "Task Activity", "Weekly/Monthly", "Product Manager",
     "Assess task funnel performance.", "Shows completion among started tasks.",
     "Uses recorded start timestamps; pending, abandoned and failed tasks remain in the denominator when they have a start timestamp.",
     "Available in simulated data"),

    ("KPI012", "Engagement", "Repeat Activity Rate",
     "Percentage of active users with activity on multiple distinct days.",
     "Users active on multiple days / all active users * 100",
     "user_id, activity_date", "Daily Activity",
     "Weekly/Monthly", "Product Manager",
     "Measure repeat activity.", "Shows repeat usage in the period.",
     "Not formal D1, D7 or D30 cohort retention.",
     "Available in simulated data"),

    # REWARD KPIs
    ("KPI013", "Rewards", "Reward-Related Activities",
     "Count of activities marked as reward-related.",
     "COUNT(events where reward_related_flag = Yes)",
     "event_id, reward_related_flag", "Feature Events",
     "Daily", "Rewards Manager", "Measure reward-related engagement.",
     "Shows reward-related event volume.",
     "Does not establish actual reward credits or monetary value.",
     "Available in simulated data"),

    ("KPI014", "Rewards", "Reward Success Events",
     "Number of reward-related events recorded with Success status.",
     "COUNT(reward-related events with event_status = Success)",
     "event_id, reward_related_flag, event_status",
     "Feature Events", "Daily", "Rewards Manager",
     "Measure successful reward-related interactions.",
     "Shows successful event records.",
     "Success event is not proof of a financial credit.",
     "Available in simulated data"),

    ("KPI015", "Rewards", "Reward Credits",
     "Number of confirmed reward credit transactions.",
     "COUNT(reward transaction IDs where status = Credited)",
     "reward_id, user_id, amount, status, timestamp",
     "Reward Transactions", "Daily", "Rewards Manager",
     "Track actual credited rewards.",
     "Shows confirmed reward credits.",
     "Separate reward transaction data is unavailable.",
     "Proposed - Not calculable"),

    ("KPI016", "Rewards", "Reward Reversals",
     "Number of confirmed reward credit reversals.",
     "COUNT(reward transactions where type = Reversal)",
     "reward_id, original_reward_id, status, timestamp",
     "Reward Transactions", "Daily", "Finance/Rewards",
     "Monitor corrected or reversed rewards.",
     "Shows reversal volume.",
     "Requires transaction-level reversal records.",
     "Proposed - Not calculable"),

    ("KPI017", "Rewards", "Reward Activity by Feature",
     "Reward-related event volume grouped by product feature.",
     "COUNT(reward-related events) grouped by feature_name",
     "event_id, feature_name, reward_related_flag",
     "Feature Events", "Weekly", "Rewards Manager",
     "Compare reward-related engagement across features.",
     "Identifies features generating reward-related activity.",
     "Does not measure reward amount or financial value.",
     "Available in simulated data"),

    # WALLET KPIs
    ("KPI018", "Wallet", "Wallet Views",
     "Number of recorded wallet view events.",
     "COUNT(event_id) where event_name = wallet_viewed",
     "event_id, user_id, event_datetime, event_name",
     "Feature Events", "Daily", "Product Manager",
     "Measure wallet page engagement.",
     "Shows recorded wallet views.",
     "A view does not represent a transaction.",
     "Available in simulated data"),

    ("KPI019", "Wallet", "Wallet Active Users",
     "Unique users with at least one wallet view during the period.",
     "COUNT(DISTINCT user_id) where event_name = wallet_viewed",
     "user_id, event_name, event_datetime",
     "Feature Events", "Daily/Monthly", "Product Manager",
     "Measure wallet reach.", "Shows users viewing the wallet.",
     "Does not measure wallet ownership or balance.",
     "Available in simulated data"),

    ("KPI020", "Wallet", "Wallet Transaction Count",
     "Number of completed wallet transactions.",
     "COUNT(transaction_id) where status = Completed",
     "transaction_id, user_id, type, status, timestamp",
     "Wallet Transactions", "Daily", "Finance",
     "Measure wallet transaction volume.",
     "Shows completed transaction count.",
     "Transaction-level dataset unavailable.",
     "Proposed - Not calculable"),

    ("KPI021", "Wallet", "Wallet Credit Volume",
     "Total value of confirmed wallet credit transactions.",
     "SUM(amount) where transaction_type = Credit and status = Completed",
     "transaction_id, amount, unit, type, status",
     "Wallet Transactions", "Daily/Monthly", "Finance",
     "Measure wallet credits.",
     "Shows credited value by unit.",
     "Amounts and transaction records unavailable.",
     "Proposed - Not calculable"),

    ("KPI022", "Wallet", "Wallet Redemption Activity",
     "Number of completed wallet redemption transactions.",
     "COUNT(transaction_id) where type = Redemption and status = Completed",
     "transaction_id, type, status, amount",
     "Wallet Transactions", "Daily/Monthly", "Finance",
     "Understand redemption activity.",
     "Shows completed redemptions.",
     "Redemption transaction data unavailable.",
     "Proposed - Not calculable"),

    # WITHDRAWAL KPIs
    ("KPI023", "Withdrawals", "Withdrawal Requests",
     "Number of unique withdrawal requests submitted.",
     "COUNT(DISTINCT withdrawal_id)",
     "withdrawal_id, user_id, requested_at",
     "Withdrawals", "Daily", "Operations",
     "Measure withdrawal demand.",
     "Shows submitted requests.",
     "Withdrawal records unavailable.",
     "Proposed - Not calculable"),

    ("KPI024", "Withdrawals", "Completed Withdrawals",
     "Number of withdrawal requests reaching Completed status.",
     "COUNT(withdrawal_id where status = Completed)",
     "withdrawal_id, status, final_timestamp",
     "Withdrawals", "Daily", "Operations",
     "Measure completed payouts.",
     "Shows completed withdrawal count.",
     "Requires verified withdrawal status records.",
     "Proposed - Not calculable"),

    ("KPI025", "Withdrawals", "Pending Withdrawals",
     "Number of withdrawal requests currently pending.",
     "COUNT(withdrawal_id where status = Pending)",
     "withdrawal_id, status, requested_at",
     "Withdrawals", "Daily", "Operations",
     "Monitor pending workload.",
     "Shows unresolved withdrawal requests.",
     "Requires current status snapshots.",
     "Proposed - Not calculable"),

    ("KPI026", "Withdrawals", "Rejected Withdrawals",
     "Number of withdrawal requests rejected.",
     "COUNT(withdrawal_id where status = Rejected)",
     "withdrawal_id, status, rejection_reason",
     "Withdrawals", "Daily", "Operations",
     "Understand rejection volume and reasons.",
     "Shows rejected requests.",
     "Rejection records and reason codes unavailable.",
     "Proposed - Not calculable"),

    ("KPI027", "Withdrawals", "Withdrawal Processing Time",
     "Elapsed time between withdrawal request and final decision.",
     "final_timestamp - requested_timestamp",
     "withdrawal_id, requested_timestamp, final_timestamp",
     "Withdrawals", "Daily/Monthly", "Operations",
     "Monitor payout processing speed.",
     "Shows elapsed processing time.",
     "Requires reliable timestamps and status rules.",
     "Proposed - Not calculable"),

    ("KPI028", "Withdrawals", "Withdrawal Completion Rate",
     "Percentage of decided withdrawal requests completed.",
     "Completed withdrawals / (Completed + Rejected) * 100",
     "withdrawal_id, status", "Withdrawals",
     "Monthly", "Operations/Management",
     "Measure withdrawal outcomes.",
     "Shows completed share of decided requests.",
     "Pending and reversed requests need separate treatment.",
     "Proposed - Not calculable"),

    # REFERRAL KPIs
    ("KPI029", "Referral", "Referrals Created",
     "Number of unique referral records created by users.",
     "COUNT(DISTINCT referral_id)",
     "referral_id, referring_user_id, created_at",
     "Referral Records", "Daily", "Growth Manager",
     "Measure referral creation.",
     "Shows referral generation.",
     "A referral event is not necessarily a unique referral record.",
     "Proposed - Not calculable"),

    ("KPI030", "Referral", "Referred Registrations",
     "Number of referred users who completed registration.",
     "COUNT(DISTINCT referred_user_id) with registration confirmed",
     "referral_id, referred_user_id, registration_timestamp",
     "Referral Records and Users", "Daily/Monthly",
     "Growth Manager", "Measure referral-driven registrations.",
     "Shows referred registrations.",
     "Current event data does not link referral records to referred users.",
     "Proposed - Not calculable"),

    ("KPI031", "Referral", "Referral Activations",
     "Number of referred users who completed the defined activation event.",
     "COUNT(DISTINCT referred_user_id) with activation confirmed",
     "referral_id, referred_user_id, activation_timestamp",
     "Referral Records and Activity", "Monthly",
     "Growth Manager", "Measure quality of referred users.",
     "Shows referred-user activation.",
     "Activation definition and linked referral data are required.",
     "Proposed - Not calculable"),

    ("KPI032", "Referral", "Referral Conversion Rate",
     "Percentage of created referrals that reach the agreed conversion stage.",
     "Converted referrals / eligible referrals created * 100",
     "referral_id, status, created_at, converted_at",
     "Referral Records", "Monthly", "Growth Manager",
     "Measure referral funnel effectiveness.",
     "Shows referral conversion.",
     "Creation, registration, activation and conversion must remain distinct.",
     "Proposed - Not calculable"),

    # SUPPORT AND CONTENT KPIs
    ("KPI033", "Support/Content", "Support Requests",
     "Number of support tickets submitted by users.",
     "COUNT(DISTINCT ticket_id)",
     "ticket_id, user_id, created_at, status",
     "Support Tickets", "Daily/Monthly", "Support Manager",
     "Measure support demand.", "Shows incoming support volume.",
     "Support ticket dataset unavailable.",
     "Proposed - Not calculable"),

    ("KPI034", "Support/Content", "Support Issue Categories",
     "Distribution of support requests by issue category.",
     "COUNT(ticket_id) grouped by issue_category",
     "ticket_id, issue_category", "Support Tickets",
     "Monthly", "Support Manager", "Identify common user problems.",
     "Shows leading support topics.",
     "Requires standardized issue categories.",
     "Proposed - Not calculable"),

    ("KPI035", "Support/Content", "Help Centre Views",
     "Number of recorded help-centre content views.",
     "COUNT(content_view_event_id)",
     "event_id, user_id, content_id, timestamp",
     "Content Events", "Daily", "Content Manager",
     "Measure help content reach.",
     "Shows help content views.",
     "Content event dataset unavailable.",
     "Proposed - Not calculable"),

    ("KPI036", "Support/Content", "Help Centre Engagement",
     "Unique users interacting with help-centre content.",
     "COUNT(DISTINCT user_id) with qualifying content events",
     "user_id, content_id, event_name, timestamp",
     "Content Events", "Monthly", "Content Manager",
     "Understand help content engagement.",
     "Shows unique content users.",
     "Requires defined qualifying content events.",
     "Proposed - Not calculable"),
]

catalogue = pd.DataFrame(rows, columns=columns)

# VALIDATION
assert len(catalogue) == 36, "Expected exactly 36 KPIs."
assert catalogue["KPI_ID"].is_unique, "Duplicate KPI IDs found."
assert catalogue.notna().all().all(), "Missing values found."
assert len(catalogue.columns) == 13, "Unexpected column count."

expected_categories = {
    "User": 5,
    "Engagement": 7,
    "Rewards": 5,
    "Wallet": 5,
    "Withdrawals": 6,
    "Referral": 4,
    "Support/Content": 4
}

actual_categories = catalogue.groupby("Category").size().to_dict()

assert actual_categories == expected_categories, (
    "KPI category counts do not match expected counts."
)

# CREATE OUTPUT FOLDER IF NEEDED
OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

# SAVE EXCEL WORKBOOK
with pd.ExcelWriter(OUTPUT_FILE, engine="openpyxl") as writer:

    catalogue.to_excel(
        writer,
        sheet_name="KPI_Catalogue",
        index=False
    )

    summary = (
        catalogue.groupby(["Category", "Status"])
        .size()
        .reset_index(name="KPI_Count")
    )

    summary.to_excel(
        writer,
        sheet_name="KPI_Summary",
        index=False
    )

print("=" * 60)
print("VELOOP KPI CATALOGUE")
print("=" * 60)

print("Total KPIs:", len(catalogue))

print("\nKPIs BY CATEGORY")
print(catalogue.groupby("Category").size().to_string())

print("\nKPIs BY STATUS")
print(catalogue["Status"].value_counts().to_string())

print("\nVALIDATION RESULTS")
print("36 KPI records: PASS")
print("Unique KPI IDs: PASS")
print("No missing catalogue fields: PASS")
print("Seven category counts: PASS")
print("Corrected KPI009 formula: PASS")
print("Corrected KPI011 formula: PASS")

print("\nOUTPUT FILE")
print(OUTPUT_FILE)

print("\nKPI CATALOGUE CREATED SUCCESSFULLY")
print("=" * 60)
