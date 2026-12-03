
from pathlib import Path
import pandas as pd

# Project paths
BASE_DIR = Path(__file__).resolve().parents[1]

RAW_FILE = (
    BASE_DIR / "Data" / "Raw_Data"
    / "VELOOP_Simulated_User_Behavior_1000.xlsx"
)

OUTPUT_FILE = (
    BASE_DIR / "Reports" / "VELOOP_Wallet_Analysis.xlsx"
)

# Read data
events = pd.read_excel(RAW_FILE, sheet_name="03_Feature_Events")
daily = pd.read_excel(RAW_FILE, sheet_name="04_Daily_Activity")

print("=" * 60)
print("VELOOP WALLET ANALYSIS")
print("=" * 60)

# Wallet events
wallet_events = events[
    events["feature_name"] == "Wallet"
].copy()

# Daily wallet activity
wallet_daily = daily[
    daily["wallet_activity"].astype(str).str.strip().str.lower()
    .isin(["yes", "1", "true"])
].copy()

# Overall summary
summary = pd.DataFrame({
    "Metric": [
        "Total Wallet Events",
        "Unique Users Viewing Wallet",
        "Unique Wallet Sessions",
        "Total Daily Activity Records",
        "Daily Records With Wallet Activity",
        "Daily Records Without Wallet Activity",
        "Unique Users With Daily Wallet Activity",
        "Wallet Activity Percentage",
        "First Wallet Activity Date",
        "Last Wallet Activity Date"
    ],
    "Value": [
        len(wallet_events),
        wallet_events["user_id"].nunique(),
        wallet_events["session_id"].nunique(),
        len(daily),
        len(wallet_daily),
        len(daily) - len(wallet_daily),
        wallet_daily["user_id"].nunique(),
        round(len(wallet_daily) / len(daily) * 100, 2),
        wallet_daily["activity_date"].min(),
        wallet_daily["activity_date"].max()
    ]
})

# Wallet event status
event_status = (
    wallet_events["event_status"]
    .value_counts()
    .rename_axis("Event_Status")
    .reset_index(name="Records")
)

# Daily wallet activity summary
daily_summary = pd.DataFrame({
    "Wallet_Activity": ["Yes", "No"],
    "Daily_Records": [
        (daily["wallet_activity"] == "Yes").sum(),
        (daily["wallet_activity"] == "No").sum()
    ]
})

# Users with most wallet activity records
user_summary = (
    wallet_daily.groupby("user_id")
    .size()
    .reset_index(name="Wallet_Active_Days")
    .sort_values("Wallet_Active_Days", ascending=False)
)

# Data coverage and limitations
limitations = pd.DataFrame({
    "Area": [
        "Wallet Views",
        "Wallet Transactions",
        "Wallet Balance",
        "Withdrawals",
        "Withdrawal Status",
        "Payment Details"
    ],
    "Data_Availability": [
        "Available",
        "Not Available",
        "Not Available",
        "Not Available",
        "Not Available",
        "Not Available"
    ],
    "Recommendation": [
        "Analyse wallet engagement",
        "Request transaction-level data",
        "Request wallet balance snapshots",
        "Request withdrawal records",
        "Request withdrawal status history",
        "Request payment records"
    ]
})

# Display
print("\nOVERALL SUMMARY")
print(summary.to_string(index=False))

print("\nWALLET EVENT STATUS")
print(event_status.to_string(index=False))

print("\nDAILY WALLET ACTIVITY")
print(daily_summary.to_string(index=False))

print("\nTOP 10 USERS BY WALLET ACTIVE DAYS")
print(user_summary.head(10).to_string(index=False))

# Save report
with pd.ExcelWriter(OUTPUT_FILE, engine="openpyxl") as writer:
    summary.to_excel(
        writer, sheet_name="Overall_Summary", index=False
    )
    event_status.to_excel(
        writer, sheet_name="Wallet_Event_Status", index=False
    )
    daily_summary.to_excel(
        writer, sheet_name="Daily_Wallet_Activity", index=False
    )
    user_summary.to_excel(
        writer, sheet_name="User_Wallet_Activity", index=False
    )
    limitations.to_excel(
        writer, sheet_name="Data_Limitations", index=False
    )

print("\n" + "=" * 60)
print("WALLET REPORT CREATED SUCCESSFULLY")
print(OUTPUT_FILE)
print("=" * 60)
