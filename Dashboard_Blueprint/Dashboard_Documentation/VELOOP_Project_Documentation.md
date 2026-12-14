# VELOOP REWARDS
## Product Analytics, Data Readiness & Data Management Blueprint

**Project Documentation**

**Prepared by:** RAMU SUDA  
**Project:** VELOOP Rewards – Data Analyst Internship, Task 01  
**Project Type:** Product Analytics and Data Management  
**Tools:** Python, Excel, Power BI, DAX, Git and GitHub  
**Repository:** https://github.com/ram-analyst/VELOOP-Rewards-Data-Analytics  
**Data Environment:** Simulated VELOOP Rewards dataset  
**Project Status:** Analytics implementation and portfolio documentation completed; additional assignment specifications subject to final verification.

---

# 1. Executive Summary

The VELOOP Rewards analytics project focuses on establishing a structured foundation for product analytics, data readiness, data quality management and business intelligence reporting.

The project uses simulated user, session, feature-event, task, reward, referral and wallet-related data to demonstrate how a digital rewards platform can organize its data and transform raw records into meaningful business insights.

The work includes data inventory, data cleaning, data quality assessment, exploratory analysis, KPI development, data modelling and an interactive seven-page Power BI dashboard.

The project also identifies limitations in the available dataset and provides recommendations for improving future analytics capabilities.

**Important:** All numerical results in this document are derived from simulated project data. They do not represent actual VELOOP customer activity, financial performance or production-system results.

# 2. Project Objectives

The primary objectives are:

1. Understand the structure and availability of the supplied data.
2. Identify missing values, duplicates and data consistency issues.
3. Prepare reliable cleaned datasets for analysis.
4. Analyse user behaviour and product engagement.
5. Develop measurable product and operational KPIs.
6. Establish a logical data model for reporting.
7. Create an interactive Power BI dashboard.
8. Document data limitations and analytical assumptions.
9. Recommend improvements to data collection and management.
10. Present the project in a professional, maintainable GitHub repository.

# 3. Project Scope

The project covers the following analytical areas:

- User registration and user activity.
- User acquisition and segmentation.
- Session activity and engagement.
- Feature usage and performance.
- Rewards and experience points.
- Task completion and task status.
- Referral activity.
- Wallet-related activity.
- Data quality and reporting readiness.

The analysis is based on the supplied simulated datasets and documented assumptions.

It does not establish that every proposed product event, financial transaction or operational workflow exists in VELOOP's production environment.

# 4. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data profiling, cleaning, validation and analysis |
| Pandas | Data manipulation and transformation |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Seaborn | Exploratory visual analysis |
| Microsoft Excel | Data review, KPI catalogues and reports |
| Power BI | Interactive dashboard development |
| DAX | Measures and analytical calculations |
| Power Query | Data transformation and preparation |
| Git | Version control |
| GitHub | Project repository and collaboration |

# 5. Data Sources and Dataset Overview

The project uses two primary raw workbooks:

1. `VELoop_Rewards_Data_01.xlsx`
2. `VELOOP_Simulated_User_Behavior_1000.xlsx`

The project also maintains cleaned versions of the user and event datasets.

## 5.1 Main analytical datasets

| Dataset | Analytical purpose |
|---|---|
| User data | Registration, acquisition and user attributes |
| Session data | Session activity and duration |
| Daily activity data | User activity over time |
| Feature event data | Product feature interactions |
| Task data | Task status and completion |
| Milestone data | User milestone activity |
| Reward and XP data | Reward-related engagement |
| Referral data | Referral-related activity |
| Wallet data | Wallet-related activity |

The available datasets are not equivalent to a complete production transaction system. The interpretation of each dataset must respect its actual fields and coverage.

# 6. Data Cleaning and Preparation

Python was used to inspect and prepare the supplied datasets.

The preparation process included:

- Inspecting workbook sheets and column structures.
- Checking row and column counts.
- Identifying duplicate records.
- Reviewing missing values.
- Standardizing data types.
- Checking key identifiers.
- Validating cleaned datasets.
- Investigating mismatched session and event counts.
- Preserving legitimate missing values rather than automatically replacing them with invented information.

## 6.1 Cleaned dataset summary

| Dataset | Rows | Key result |
|---|---:|---|
| Cleaned users | 1,000 | No duplicate user records |
| Cleaned events | 35,704 | No duplicate event records |

Missing values were retained where they represented unavailable source information. Missing information was not treated as proof of a negative business outcome.

# 7. Data Quality Assessment

The project includes data inventory, data quality audits, duplicate investigations, missing-value analysis and relationship validation.

Important checks included:

- Duplicate user and event records.
- Missing user attributes.
- Missing activity timestamps.
- Session count differences.
- Unmatched session and event records.
- Missing session identifiers in some milestone records.
- Referential integrity between analytical tables.

## 7.1 Data quality approach

Each quality issue should be evaluated using:

1. The affected dataset and field.
2. The number of affected records.
3. The potential impact on analysis.
4. The recommended correction or investigation.
5. Whether the issue can be resolved from available evidence.

A data quality issue should not be silently removed simply to make a report appear complete.

# 8. Data Model

The project uses a dimensional reporting approach, separating descriptive dimensions from analytical fact tables.

### Main dimension tables

- `DimUser`
- `DimLoan` is not applicable to this rewards project.
- `DimDate`
- Other descriptive dimensions where supported by the source model.

### Main fact tables

- `FactSessions`
- `FactFeatureEvents`
- `FactTaskActivity`
- `FactMilestones`
- Other analytical activity tables where available.

The model is documented in the data model blueprint and relationship validation workbook.

Relationships should use appropriate keys and avoid ambiguous filter paths. Where source identifiers are missing, the limitation should be documented rather than hidden.

# 9. Key Performance Indicators

The project developed a KPI catalogue to define metrics, calculation methods, dimensions, units, data sources and interpretation.

## 9.1 Main project metrics

| KPI | Simulated project result |
|---|---:|
| Registered Users | 1,000 |
| Active Users | 984 |
| Inactive Users | 16 |
| Returning Users | 826 |
| Total Sessions | 7,913 |
| Feature Events | 35,704 |
| Completed Tasks | 5,627 |
| Total Task Records | 9,846 |
| Reward Activities | 18,834 |
| Daily Activity Records | 6,667 |
| Average Active Days per User | 6.78 |
| Average Session Duration | 51.81 seconds |
| Average Events per Session | 4.51 |
| Reward Success Events | 8,765 |
| Referral Events | 2,521 |
| Wallet Events | 2,172 |

These figures describe the available simulated project data and should not be presented as actual company KPIs.

## 9.2 KPI interpretation

The project distinguishes repeat activity from formal retention measurement.

For example, the repeat activity rate of 83.94% is not automatically equivalent to Day 1, Day 7 or Day 30 cohort retention.

A production retention calculation requires clearly defined cohort dates, qualifying activity events and observation windows.

# 10. Power BI Dashboard

The project contains seven interactive dashboard pages.

## 10.1 Executive Overview

Provides a high-level summary of user activity, engagement, sessions and important project KPIs.

## 10.2 User Analytics

Focuses on user activity, user distribution, acquisition and behavioural patterns.

## 10.3 Engagement Analytics

Examines sessions, daily activity and user engagement patterns.

## 10.4 Feature Performance

Evaluates feature-event activity, usage and event outcomes.

## 10.5 Rewards and Tasks

Analyses reward-related activity, task records and task completion status.

## 10.6 Referral and Wallet

Provides visibility into referral and wallet-related activity available in the simulated dataset.

## 10.7 Data Quality and Coverage

Summarizes the available dataset coverage and selected data quality indicators.

## 10.8 Important Power BI measures

The dashboard includes measures for key business indicators.

Example DAX measure for reward success events:

```DAX
Reward Success Events =
CALCULATE (
    COUNTROWS ( FactFeatureEvents ),
    FactFeatureEvents[event_status] = "Success",
    FactFeatureEvents[reward_related_flag] = "Yes"
)
```

The verified result in the project dashboard is 8,765 reward success events.

# 11. Analytical Findings

The simulated dataset demonstrates several useful product analytics patterns.

1. The dataset contains 1,000 registered users, of whom 984 are classified as active under the project's activity definition.
2. The platform dataset contains 7,913 session records.
3. Feature interaction data contains 35,704 event records.
4. Task records provide visibility into completed, abandoned, failed and pending activities.
5. Reward-related events provide a basis for examining reward engagement.
6. Referral and wallet event records provide an initial view of those product areas.

These findings demonstrate the value of structured event data and KPI definitions.

They should not be interpreted as proof of actual product growth, customer satisfaction or financial success.

# 12. Data Limitations and Assumptions

The following limitations must be considered when interpreting the results.

- The supplied datasets are simulated.
- Some user attributes contain missing values.
- Some milestone records do not contain session identifiers.
- Session counts and daily activity counts require careful reconciliation.
- The available wallet records do not establish a complete financial transaction and withdrawal lifecycle.
- Some task records lack sufficient timestamps or failure details for deeper operational analysis.
- Referral activity records do not necessarily establish successful referral conversion.
- Repeat activity is not a substitute for cohort-based retention.
- Proposed product events must be validated with the actual engineering and product teams.

No unavailable production information has been invented to fill these gaps.

# 13. Data Governance and Privacy Recommendations

A production analytics environment should establish:

- Clear ownership of business data.
- Role-based access controls.
- Appropriate handling of personally identifiable information.
- Documented data retention rules.
- Defined data quality checks.
- Controlled access to sensitive financial and wallet information.
- Consistent event naming conventions.
- Documented metric definitions.
- Version control for analytics specifications.
- Periodic data quality reviews.

Only the minimum personal information necessary for an analytical purpose should be made available to reporting users.

# 14. Recommended Analytics Event Standards

A future production event tracking plan should define the following for each event:

| Field | Description |
|---|---|
| event_name | Standard event identifier |
| event_id | Unique event identifier |
| user_id | User identifier |
| event_timestamp | Event occurrence timestamp |
| session_id | Session identifier where applicable |
| platform | Platform or application environment |
| feature_name | Product feature |
| event_status | Event outcome |
| event_properties | Additional approved event attributes |

Event names, properties and validation rules should be reviewed with the product and engineering teams before production implementation.

# 15. Data Pipeline Proposal

A recommended future architecture is:

**Source Systems → Data Ingestion → Raw Data Storage → Data Validation → Transformation → Analytical Data Model → Power BI Reporting**

The pipeline should support:

- Scheduled data ingestion.
- Schema validation.
- Duplicate detection.
- Missing-value monitoring.
- Transformation logging.
- Error reporting.
- Historical data retention.
- Reconciliation between source and reporting totals.

This is a proposed architecture, not a claim that a production pipeline has already been deployed.

# 16. Implementation Roadmap

| Phase | Recommended activity |
|---|---|
| Phase 1 | Validate source data and business definitions |
| Phase 2 | Finalize product data audit and coverage matrix |
| Phase 3 | Approve event tracking plan and data dictionary |
| Phase 4 | Confirm KPI definitions with business stakeholders |
| Phase 5 | Implement and validate production data pipelines |
| Phase 6 | Establish governance and data quality monitoring |
| Phase 7 | Validate production dashboards and reporting |

Prioritization should be agreed with VELOOP's product, business and engineering stakeholders.

# 17. Project Deliverables

The repository contains the following main project materials:

| Deliverable | Repository location |
|---|---|
| Project README | `README.md` |
| Cleaned user dataset | `Data/Cleaned_Data/VELOOP_Users_Cleaned.xlsx` |
| Cleaned event dataset | `Data/Cleaned_Data/VELOOP_Event_Data_Cleaned.xlsx` |
| Python analysis scripts | `Python/` |
| KPI catalogue | `Excel/VELOOP_KPI_Catalogue_Final.xlsx` |
| Data model blueprint | `Data_Model/VELOOP_Data_Model_Blueprint.xlsx` |
| Relationship validation | `Data_Model/VELOOP_Relationship_Validation.xlsx` |
| Dashboard requirements | `Dashboard_Blueprint/Dashboard_Requirements/` |
| Dashboard design | `Dashboard_Blueprint/Dashboard_Design/` |
| Power BI dashboard | `PowerBI/VELOOP_Rewards_Analytics_Dashboard.pbix` |
| Dashboard PDF | `Outputs/VELOOP_Rewards_Analytics_Dashboard.pdf` |
| Final project report | `Reports/VELOOP_Final_Project_Report.md` |
| Project presentation | `Presentation/VELOOP_Rewards_Data_Analytics_Project.pptx` |

Additional assignment-specific specifications should be tracked separately and marked complete only after their contents have been verified.

# 18. Conclusion

The VELOOP Rewards project demonstrates an end-to-end analytical workflow using simulated product data.

It covers data inspection, cleaning, validation, exploratory analysis, KPI development, data modelling and interactive business intelligence reporting.

The project also highlights the importance of reliable event tracking, consistent business definitions, data governance and transparent documentation of data limitations.

The completed work provides a foundation for further product analytics development and demonstrates practical skills in Python, Excel, Power BI, DAX and GitHub.

The next stage is to validate all assignment-specific specifications against the original VELOOP Task 01 requirements and obtain confirmation of any production implementation or deployment expectations.

---

# 19. Author

**RAMU SUDA**  
Data Analyst Project – VELOOP Rewards Internship Program

GitHub: https://github.com/ram-analyst

Project Repository: https://github.com/ram-analyst/VELOOP-Rewards-Data-Analytics

**Project Data Disclaimer:** This project uses simulated data for educational, analytical and portfolio demonstration purposes. All results are illustrative and must not be represented as actual VELOOP production performance.