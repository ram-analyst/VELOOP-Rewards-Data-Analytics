# VELOOP Rewards - Product Analytics, Data Readiness & Data Management Blueprint

## 1. Project Overview

This project analyzes simulated VELOOP Rewards user-behavior data to understand user engagement, feature usage, task activity, rewards interactions, referrals, and data quality.

The project combines data inspection, quality assessment, KPI development, data modeling, and interactive Power BI dashboards.

**Important:** The datasets are simulated and are used for analytical and demonstration purposes. The findings do not represent actual VELOOP production or business performance.

## 2. Project Objectives

- Understand user registration and engagement patterns.
- Analyze sessions and feature usage.
- Evaluate task completion and task status distribution.
- Explore referral and wallet-related activity.
- Identify data quality issues and limitations.
- Develop a structured analytical data model.
- Build interactive Power BI dashboards.
- Document additional data requirements for future analysis.

## 3. Tools and Technologies

- Python
- Pandas and NumPy
- Microsoft Excel
- Microsoft Power BI
- DAX
- SQL concepts and data modeling
- Git and GitHub

## 4. Data Sources

The project uses two supplied Excel workbooks:

1. `VELoop_Rewards_Data_01.xlsx`
2. `VELOOP_Simulated_User_Behavior_1000.xlsx`

The simulated user-behavior workbook includes user, session, feature-event, daily-activity, task-activity, and milestone datasets.

## 5. Project Activities

### Data Understanding and Quality Assessment
- Inspected workbook sheets, dimensions, columns, and data types.
- Examined missing values and duplicate records.
- Reviewed data dictionary information.
- Identified inconsistencies and data limitations.
- Preserved missing values where business rules were unavailable.

### Data Modeling
- Designed dimension and fact tables.
- Created user and date relationships.
- Reviewed relationship cardinality and filter direction.
- Created DAX measures for dashboard analysis.

### Power BI Dashboard Development
The project contains seven dashboard pages:

1. Executive Overview
2. User Analytics
3. Engagement Analytics
4. Feature Performance
5. Rewards and Tasks
6. Referral and Wallet
7. Data Quality and Coverage

## 6. Key Analytical Measures

The dashboards include measures such as:

- Total Registered Users
- Total Active Users
- Total Sessions
- Total Feature Events
- Total Completed Tasks
- Task Completion Rate
- Repeat Activity Rate
- Average Session Duration
- Successful, Failed, and Abandoned Event Rates
- Referral and Wallet Event Counts

Values should be interpreted in the context of the supplied simulated datasets and their documented limitations.

## 7. Important Data Limitations

- The datasets are simulated.
- Transaction-level wallet and withdrawal records are not available.
- Some task completion timestamps and failure reasons are missing.
- Some milestone records do not contain session IDs.
- Session counts differ between session-level and daily-activity data.
- Repeat activity is not equivalent to formal D1, D7, or D30 cohort retention.
- Some features have no recorded successful events in the available data.

These limitations are documented rather than resolved through unsupported assumptions.

## 8. Dashboard Output

Power BI dashboard:

`PowerBI/VELOOP_Rewards_Analytics_Dashboard.pbix`

PDF export:

`Outputs/VELOOP_Rewards_Analytics_Dashboard.pdf`

The PDF contains the seven dashboard pages for convenient review.

## 9. Project Outcome

This project demonstrates an end-to-end analytical workflow involving data inspection, data quality assessment, data modeling, KPI development, and interactive dashboard creation.

It also identifies additional data requirements and business-rule clarifications needed before drawing conclusions from real production data.

## 10. Disclaimer

This is an educational and analytical project based on simulated data. It is not an official VELOOP business-performance report and should not be interpreted as representing actual company operations.

## Final Project Deliverables

The following deliverables are available in this repository:

## 🌐 Live Project Dashboard

**Live Website:** https://velop-rewards-analytics.netlify.app

The VELOOP Rewards Data Analytics project is deployed and publicly accessible through Netlify.

| Deliverable | File |
|---|---|
| Power BI Dashboard | [Open PBIX](PowerBI/VELOOP_Rewards_Analytics_Dashboard.pbix) |
| Dashboard PDF | [View Dashboard PDF](Outputs/VELOOP_Rewards_Analytics_Dashboard.pdf) |
| Final Project Report | [View Report](Reports/VELOOP_Final_Project_Report.md) |
| Dashboard Documentation | [View Documentation](Dashboard_Blueprint/Dashboard_Documentation/VELOOP_Dashboard_Documentation.md) |
| Project Presentation | [View Presentation](Presentation/VELOOP_Rewards_Data_Analytics_Project.pptx) |
| KPI Catalogue | [View KPI Catalogue](Excel/VELOOP_KPI_Catalogue_Final.xlsx) |
| Data Model Blueprint | [View Data Model](Data_Model/VELOOP_Data_Model_Blueprint.xlsx) |


**Note:** This project uses simulated data and is intended for learning and portfolio demonstration purposes.
