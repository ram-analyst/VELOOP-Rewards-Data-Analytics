# VELOOP Rewards Analytics
### Product Analytics, Data Readiness & Data Management Blueprint

**Prepared by:** RAMU SUDA  
**Project:** Data Analyst Internship – Task 01  
**Project Classification:** Simulated / Fictional Data  
**Repository:** [VELOOP Rewards Data Analytics](https://github.com/ram-analyst/VELOOP-Rewards-Data-Analytics)  
## 🌐 Project Website

Explore the professional VELOOP Rewards Analytics project website:

[🚀 Visit VELOOP Project Website](https://velop-rewards-analytics.netlify.app)

---

## 1. Project Overview

VELOOP Rewards Analytics is an end-to-end product analytics and data readiness project developed as part of the Data Analyst Internship – Task 01.

The project focuses on understanding user behaviour, engagement, feature adoption, task activity, rewards interactions, referral activity, wallet-related events, and data quality within a simulated rewards platform.

It combines data exploration, data cleaning, quality assessment, KPI development, analytical data modelling, documentation, and interactive Power BI dashboard development.

The objective is to establish a structured analytics foundation that can support future product decisions, business reporting, and engineering implementation.

> **Important Data Disclaimer:** All datasets used in this project are simulated or fictional. The analysis does not represent actual VELOOP production data, real customers, financial transactions, or official company performance.

## 2. Project Objectives

- Understand user registration and acquisition patterns.
- Analyse user engagement and session behaviour.
- Evaluate feature adoption and feature performance.
- Measure task activity and completion patterns.
- Explore rewards, XP, referral, and wallet-related activity.
- Identify missing values, duplicate records, inconsistencies, and data limitations.
- Develop a structured analytical data model.
- Define business KPIs and measurement logic.
- Build interactive Power BI dashboards.
- Document data gaps, assumptions, governance requirements, and future improvements.
- Provide a developer-focused analytics handoff and implementation roadmap.

## 3. Tools and Technologies

| Technology | Purpose |
|---|---|
| Python | Data analysis, cleaning, and validation |
| Pandas | Data manipulation and profiling |
| NumPy | Numerical analysis |
| Microsoft Excel | Data documentation, KPI catalogues, and reports |
| Microsoft Power BI | Interactive dashboard development |
| DAX | KPI calculations and analytical measures |
| SQL Concepts | Relational data modelling and analytical design |
| Git | Version control |
| GitHub | Source code and project documentation hosting |
| Netlify | Live project website deployment |

## 4. Data Sources

The project uses two supplied Excel workbooks containing simulated datasets.

### Source 1: VELOOP Rewards Data

`VELoop_Rewards_Data_01.xlsx`

Important sheets include:
- Users_1000_Clean
- Users_Messy_Audit
- Data_Dictionary
- Synthetic_Summary
- README_Data_Status

### Source 2: Simulated User Behaviour Data

`VELOOP_Simulated_User_Behavior_1000.xlsx`

Important sheets include:
- Users
- Sessions
- Feature_Events
- Daily_Activity
- Task_Activity
- Milestones
- Feature_Usage
- Data_Dictionary
- Event_Data_Quality_Audit

### Data Preparation

The project includes cleaned versions of the user and event datasets.

- `VELOOP_Users_Cleaned.xlsx`
- `VELOOP_Event_Data_Cleaned.xlsx`

The cleaning process includes duplicate investigation, missing-value assessment, data validation, and documentation of unresolved issues.

## 5. Project Methodology

### 5.1 Data Understanding

- Inspected source workbooks and worksheet structures.
- Reviewed column names, data types, and field definitions.
- Examined dataset dimensions and relationships.
- Identified available and unavailable analytical fields.

### 5.2 Data Cleaning and Quality Assessment

- Identified duplicate user and event records.
- Investigated missing values and inconsistent records.
- Reviewed session and event count mismatches.
- Validated cleaned datasets.
- Preserved unresolved data limitations instead of introducing unsupported assumptions.

### 5.3 Data Modelling

Designed and implemented a relational analytical data model in Microsoft Power BI using seven tables.

**Dimension Tables**

- `DimUser` – Contains user-level attributes such as account status, acquisition source, age, city, platform, and registration-related information.
- `DimDate` – Provides date attributes for time-based analysis, including date, month, quarter, year, and year-month.

**Fact Tables**

- `FactSessions` – Contains session-level information, including device, entry point, events per session, and features used.
- `FactFeatureEvents` – Stores feature-event information, including event date, event datetime, event ID, event name, and event value.
- `FactDailyActivity` – Contains daily user activity measures, including active flags, activity dates, completed task counts, daily reward claims, event counts, and feature counts.
- `FactMilestones` – Stores milestone-related information, including milestone date, milestone datetime, milestone type, milestone value, session ID, and source event.
- `FactTaskActivity` – Contains task-level activity information, including activity ID, device, failure reason, reward status, session ID, task category, and task completion timestamp.

**Data Modelling Activities**

- Created user and date dimensions.
- Connected analytical fact tables to relevant dimensions.
- Established and reviewed table relationships.
- Reviewed relationship cardinality and filter direction.
- Identified relationship limitations and inactive relationships where applicable.
- Developed DAX measures for dashboard analysis.

The model supports user analytics, engagement analysis, feature performance, task activity, rewards analysis, and time-based reporting.

### 5.4 KPI Development

Developed a KPI catalogue containing more than 30 analytical KPI definitions, calculations, interpretations, and availability assessments.

### 5.5 Dashboard Development

Developed an interactive Power BI dashboard with seven analytical pages.

## 6. Power BI Dashboard

The project contains seven dashboard pages:

| No. | Dashboard Page | Analytical Focus |
|---|---|---|
| 1 | Executive Overview | Overall project and user activity |
| 2 | User Analytics | Registration and user behaviour |
| 3 | Engagement Analytics | Sessions and user engagement |
| 4 | Feature Performance | Feature usage and event outcomes |
| 5 | Rewards and Tasks | Task activity and rewards interactions |
| 6 | Referral and Wallet | Referral and wallet-related activity |
| 7 | Data Quality and Coverage | Data completeness, quality, and coverage |

### Dashboard Files

- [Power BI Dashboard (.pbix)](PowerBI/VELOOP_Rewards_Analytics_Dashboard.pbix)
- [Dashboard PDF Export](Outputs/VELOOP_Rewards_Analytics_Dashboard.pdf)
- [Dashboard Design](Dashboard_Blueprint/Dashboard_Design/VELOOP_PowerBI_Dashboard_Design.xlsx)
- [Dashboard Requirements](Dashboard_Blueprint/Dashboard_Requirements/VELOOP_Dashboard_Requirements.xlsx)

## 7. Key Analytical Results

The following figures are based on the supplied simulated datasets and the project's documented analysis.

| Metric | Result |
|---|---:|
| Registered Users | 1,000 |
| Active Users | 984 |
| Total Sessions | 7,913 |
| Feature Events | 35,704 |
| Daily Activity Records | 6,667 |
| Task Records | 9,846 |
| Completed Tasks | 5,627 |
| Task Completion Rate | 57.15% |
| Successful Feature Events | 14,428 |
| Feature Event Success Rate | 40.41% |
| Average Session Duration | 51.81 seconds |

**Interpretation:** These metrics describe the simulated project datasets only. They must not be interpreted as actual VELOOP business results.

## 8. Data Quality Findings

The project includes detailed data quality investigation, cleaning, and validation.

Important findings include:

| Data Quality Check | Finding |
|---|---|
| Messy User Dataset | 1,008 initial records |
| Duplicate User Records | 8 exact duplicates identified |
| Cleaned User Records | 1,000 |
| Initial Event Records | 35,714 |
| Duplicate Event Records | 10 identified |
| Cleaned Event Records | 35,704 |
| Missing Milestone Session IDs | 40 records |
| Session and Daily Activity Counts | Differences investigated and documented |

### Additional Data Limitations

- Some task completion timestamps and failure reasons are unavailable.
- Some milestone records do not contain session IDs.
- Session counts differ between session-level and daily-activity datasets.
- Repeat activity is not equivalent to formal D1, D7, or D30 cohort retention.
- Some features have no recorded successful events in the available data.
- Transaction-level wallet and withdrawal records are not available.

These issues are documented for future data collection and engineering improvements.

## 9. KPI Catalogue

The KPI catalogue provides structured business and analytical definitions.

It includes:
- KPI identifiers and names.
- Business definitions.
- Calculation logic.
- Required source fields.
- Interpretations.
- Availability and implementation status.
- Data limitations and dependencies.

### KPI Files

- [Final KPI Catalogue](Excel/VELOOP_KPI_Catalogue_Final.xlsx)
- [Complete KPI Catalogue](Reports/VELOOP_KPI_Catalogue_Complete.xlsx)

## 10. Project Documentation and Internship Deliverables

The repository contains documentation supporting the major deliverable categories of the internship assignment.

### Project Reports and Specifications

| Deliverable | File |
|---|---|
| Executive Summary | [Executive Summary PDF](Dashboard_Blueprint/Dashboard_Documentation/VELOOP_Executive_Summary_Ramu_Suda.pdf) |
| Product Data Audit | [Product Data Audit](Dashboard_Blueprint/Product_Data_Audit/VELOOP_Product_Data_Audit.md) |
| Data Coverage Matrix | [Coverage Matrix](Excel/VELOOP_Data_Coverage_Matrix.xlsx) |
| User Analytics Specification | [User Analytics PDF](Dashboard_Blueprint/Dashboard_Documentation/VELOOP_User_Analytics_Specification_Ramu_Suda.pdf) |
| Earning and Reward Analytics | [Earning & Reward PDF](Dashboard_Blueprint/Dashboard_Documentation/VELOOP_Earning_Reward_Analytics_Specification_Ramu_Suda.pdf) |
| Wallet and Withdrawal Analytics | [Wallet & Withdrawal PDF](Dashboard_Blueprint/Dashboard_Documentation/VELOOP_Wallet_Withdrawal_Analytics_Specification_Ramu_Suda.pdf) |
| Referral and Engagement Analytics | [Referral & Engagement PDF](Dashboard_Blueprint/Dashboard_Documentation/VELOOP_Referral_Engagement_Analytics_Specification_Ramu_Suda.pdf) |
| Event Tracking Plan | [Event Tracking Excel](Excel/VELOOP_Production_Event_Tracking_Plan.xlsx) |
| Data Dictionary | [Data Dictionary Excel](Excel/VELOOP_Data_Dictionary_80_Plus_Fields.xlsx) |
| Logical Data Model | [Data Model Blueprint](Data_Model/VELOOP_Data_Model_Blueprint.xlsx) |
| ER Diagram | [ER Diagram PDF](Excel/VELOOP_ER_Diagram_Visual.pdf) |
| KPI Catalogue | [KPI Catalogue](Excel/VELOOP_KPI_Catalogue_Final.xlsx) |
| Data Quality Audit | [Data Quality Audit](Reports/VELOOP_Data_Quality_Audit.xlsx) |
| Dashboard Blueprint | [Dashboard Design](Dashboard_Blueprint/Dashboard_Design/VELOOP_PowerBI_Dashboard_Design.xlsx) |
| Dashboard Requirements | [Dashboard Requirements](Dashboard_Blueprint/Dashboard_Requirements/VELOOP_Dashboard_Requirements.xlsx) |
| Developer Analytics Handoff | [Developer Handoff](Excel/VELOOP_Developer_Analytics_Handoff.xlsx) |
| Data Pipeline Proposal | [Data Pipeline PDF](Dashboard_Blueprint/Dashboard_Documentation/VELOOP_Data_Pipeline_Proposal_Ramu_Suda.pdf) |
| Privacy and Governance Proposal | [Privacy & Governance PDF](Dashboard_Blueprint/Dashboard_Documentation/VELOOP_Privacy_Governance_Proposal_Ramu_Suda.pdf) |
| Analytics Readiness Assessment | [Readiness Assessment PDF](Dashboard_Blueprint/Dashboard_Documentation/VELOOP_Analytics_Readiness_Assessment_Ramu_Suda.pdf) |
| Assumption and Verification Register | [Verification Register](Excel/VELOOP_Assumption_Verification_Register.xlsx) |
| Implementation Backlog | [Implementation Backlog](Excel/VELOOP_Final_Implementation_Backlog.xlsx) |
| Final Consolidated Report | [Consolidated Report PDF](Dashboard_Blueprint/Dashboard_Documentation/VELOOP_Final_Consolidated_Report_Ramu_Suda.pdf) |
| Final Project Report | [Project Report](Reports/VELOOP_Final_Project_Report.md) |

### Additional Documentation

- [Main Project Documentation](Dashboard_Blueprint/Dashboard_Documentation/VELOOP_Rewards_Project_Documentation_Ramu_Suda.pdf)
- [Data Source Register](Excel/VELOOP_Data_Source_RegisterDay1.xlsx)
- [Relationship Validation](Data_Model/VELOOP_Relationship_Validation.xlsx)
- [Analytics Gap Assessment](Excel/VELOOP_Analytics_Gap_Assessment.xlsx)
- [Analytics Change Log](Excel/VELOOP_Analytics_Change_Log.xlsx)
- [Source Verification Register](Excel/VELOOP_Source_Verification_Register.xlsx)

## 11. Python Analysis and Validation

Python scripts are organised in the `Python/` directory.

The scripts cover:

- Data inventory and profiling.
- User acquisition and behaviour analysis.
- User engagement and retention analysis.
- Feature-event analysis.
- Task activity analysis.
- Rewards and XP analysis.
- Referral and wallet analysis.
- Duplicate investigation and cleaning.
- Missing-value investigation.
- Session and event validation.
- Data quality auditing.
- Data model relationship validation.
- Dashboard design and KPI catalogue generation.

Project dependencies are documented in:

`requirements.txt`

## 12. Repository Structure

```text
VELOOP-Rewards-Data-Analytics/
│
├── Dashboard_Blueprint/
│   ├── Dashboard_Design/
│   ├── Dashboard_Documentation/
│   ├── Dashboard_Requirements/
│   └── Product_Data_Audit/
│
├── Data/
│   ├── Raw_Data/
│   └── Cleaned_Data/
│
├── Data_Model/
│
├── Excel/
│
├── Outputs/
│
├── PowerBI/
│
├── Presentation/
│
├── Python/
│
├── Reports/
│
├── README.md
│
└── requirements.txt
```

## 13. Final Project Presentation

The final project presentation summarises the project objectives, methodology, analytical findings, data readiness assessment, dashboard outputs, and recommendations.

[View VELOOP Project Presentation](Presentation/VELOOP_Rewards_Data_Analytics_Project.pptx)

## 14. Recommendations and Future Improvements

Based on the identified data limitations, the following improvements are recommended:

1. Establish consistent event tracking standards.
2. Improve session identifier coverage across related event tables.
3. Capture complete task timestamps and failure reasons.
4. Maintain transaction-level wallet and withdrawal records.
5. Establish standard definitions for active users and retention.
6. Implement automated data quality validation.
7. Introduce documented data governance and privacy controls.
8. Develop a reliable production analytics pipeline.
9. Maintain a centralised KPI definition and ownership register.

These recommendations are proposals for future implementation and are not claims about existing production systems.

## 15. Project Outcome

This project demonstrates an end-to-end product analytics workflow using simulated data.

It combines:

- Data understanding and profiling.
- Data cleaning and validation.
- Data quality assessment.
- Analytical data modelling.
- KPI definition and documentation.
- Python-based analysis.
- Interactive Power BI reporting.
- Data readiness and governance assessment.
- Developer handoff and implementation planning.

The final outcome is a structured analytics and data management blueprint that identifies existing data capabilities, analytical gaps, and future improvement opportunities.

## 16. Live Project Deployment

The project website is deployed using Netlify.

**Live Website:**  
https://velop-rewards-analytics.netlify.app

The website provides an overview of the project, workstreams, dashboard information, and analytical methodology.

## 17. Project Links

| Resource | Link |
|---|---|
| GitHub Repository | [Open Repository](https://github.com/ram-analyst/VELOOP-Rewards-Data-Analytics) |
| Live Project Website | [Open VELOOP Rewards Analytics](https://velop-rewards-analytics.netlify.app) |
| Power BI Dashboard | [Open PBIX](PowerBI/VELOOP_Rewards_Analytics_Dashboard.pbix) |
| Dashboard PDF | [View PDF](Outputs/VELOOP_Rewards_Analytics_Dashboard.pdf) |
| Final Project Report | [View Report](Reports/VELOOP_Final_Project_Report.md) |
| Project Presentation | [View PPTX](Presentation/VELOOP_Rewards_Data_Analytics_Project.pptx) |

## 18. Disclaimer

This project is an educational and analytical portfolio project based on simulated or fictional datasets.

The results, metrics, observations, and recommendations are intended for demonstration and learning purposes only. They do not represent actual VELOOP production systems, real customers, financial transactions, or official business performance.

All identified data gaps and assumptions are documented to avoid unsupported business conclusions.

---

**Project:** VELOOP Rewards Analytics  
**Task:** Data Analyst Internship – Task 01  
**Prepared by:** RAMU SUDA

**GitHub:** https://github.com/ram-analyst/VELOOP-Rewards-Data-Analytics

**Live Website:** https://velop-rewards-analytics.netlify.app
