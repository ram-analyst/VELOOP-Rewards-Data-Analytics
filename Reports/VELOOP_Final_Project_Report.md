# VELOOP Rewards – Final Data Analytics Project Report

## 1. Executive Summary

The VELOOP Rewards Data Analytics Project demonstrates an end-to-end product analytics workflow using simulated user and event data.

The project focuses on data collection, data cleaning, data quality assessment, exploratory analysis, KPI development, data modeling, and interactive Power BI dashboard development.

The final deliverable is a seven-page Power BI dashboard that provides insights into user activity, engagement, feature performance, rewards, tasks, referrals, wallet activity, and data coverage.

## 2. Project Objectives

The main objectives were to:

- Understand user activity and engagement patterns.
- Clean and validate user and event datasets.
- Identify missing values, duplicate records, and data inconsistencies.
- Analyze feature usage and performance.
- Evaluate reward, task, referral, and wallet activities.
- Develop a structured data model.
- Define and document business KPIs.
- Build interactive Power BI dashboards.
- Document data limitations and analytical findings.

## 3. Tools and Technologies

| Tool | Purpose |
|---|---|
| Python | Data cleaning, validation, and analysis |
| Pandas and NumPy | Data manipulation |
| Matplotlib and Seaborn | Exploratory analysis and visualization |
| Microsoft Excel | Data inspection and KPI documentation |
| Power BI | Interactive dashboard development |
| DAX | Analytical measures |
| Power Query | Data transformation |
| Git and GitHub | Version control and project hosting |
| Visual Studio Code | Python development and documentation |

## 4. Data Sources and Preparation

The project uses simulated VELOOP Rewards datasets.

The workflow included:

1. Reviewing the original source workbooks.
2. Creating a data inventory.
3. Investigating missing values and duplicate records.
4. Cleaning user and event datasets.
5. Validating the cleaned datasets.
6. Preparing analytical outputs.
7. Designing the data model and validating relationships.

The cleaned user dataset contains 1,000 records, and the cleaned event dataset contains 35,704 records.

The original and cleaned datasets were retained in separate project folders to support traceability.

## 5. Data Quality Assessment

Data quality checks covered:

- Missing values.
- Duplicate records.
- Data types and field consistency.
- User and event record validation.
- Session and event count differences.
- Unmatched session and milestone records.
- Data model relationship validation.

The cleaned user dataset contains 1,000 records without duplicate user records.

The cleaned event dataset contains 35,704 records without duplicate event records.

Some missing values were retained where the source did not provide reliable replacement information.

## 6. Key Analytical Findings

The following figures were obtained from the simulated datasets and project analyses.

| Metric | Result |
|---|---:|
| Registered Users | 1,000 |
| Active Users | 984 |
| Inactive Users | 16 |
| Returning Users | 826 |
| Repeat Activity Rate | 83.94% |
| Total Sessions | 7,913 |
| Daily Activity Records | 6,667 |
| Average Active Days per User | 6.78 |
| Average Session Duration | 51.81 seconds |
| Average Sessions per User | 8.04 |
| Average Events per Session | 4.51 |
| Feature Events | 35,704 |
| Reward Activities | 18,834 |
| Completed Tasks | 5,627 |
| Referral Events | 2,521 |
| Wallet Events | 2,172 |
| Reward Success Events | 8,765 |

**Interpretation:** The simulated dataset contains substantial user activity and feature engagement. The repeat activity rate indicates repeated activity within the analyzed period, but it should not be interpreted as formal cohort retention.

## 7. Task Activity Analysis

A total of 9,846 task records were analyzed.

| Task Status | Records |
|---|---:|
| Completed | 5,627 |
| Abandoned | 2,051 |
| Failed | 1,520 |
| Pending | 648 |
| Total | 9,846 |

This analysis provides an overview of task outcomes and helps identify where additional investigation of task abandonment and failures may be useful.

## 8. Power BI Dashboard Development

Seven dashboard pages were developed.

1. **Executive Overview:** High-level user and activity KPIs.
2. **User Analytics:** User characteristics and acquisition patterns.
3. **Engagement Analytics:** Sessions and daily activity.
4. **Feature Performance:** Feature usage and event outcomes.
5. **Rewards and Tasks:** Reward activities and task outcomes.
6. **Referral and Wallet:** Referral and wallet event analysis.
7. **Data Quality and Coverage:** Dataset coverage and key data metrics.

The report uses cards, charts, filters, and analytical measures to support exploration of the simulated data.

## 9. Data Model and KPI Documentation

A data model blueprint and relationship validation workbook were prepared to document the analytical structure.

A KPI catalogue was created to record metric definitions, calculation methods, data sources, units, and calculation status.

These deliverables support consistency and traceability across the analysis and dashboards.

## 10. Project Limitations

The following limitations must be considered:

- All data are simulated and do not represent actual VELOOP production performance.
- Missing values remain in some source fields.
- Some milestone records do not contain matching session identifiers.
- Session counts and daily activity counts have source-definition differences.
- Transaction-level wallet and withdrawal information is not fully available.
- Some task timestamps and failure reasons are unavailable.
- Repeat activity is not equivalent to D1, D7, or D30 cohort retention.
- Certain metrics may require further business-definition confirmation before production use.

## 11. Project Deliverables

The project includes:

- Raw and cleaned datasets.
- Python data cleaning and analysis scripts.
- Data inventory and data quality reports.
- Data model blueprint.
- Relationship validation workbook.
- KPI catalogue.
- Dashboard design and requirements documents.
- Seven-page Power BI dashboard.
- Dashboard PDF export.
- Dashboard documentation.
- GitHub repository containing the project deliverables.

## 12. Conclusion

The VELOOP Rewards Data Analytics Project demonstrates a structured analytics workflow, beginning with raw data inspection and continuing through cleaning, validation, analysis, KPI development, data modeling, and dashboard creation.

The project provides practical experience in Python, Excel, Power BI, DAX, data quality management, analytical reporting, and GitHub-based version control.

It serves as a portfolio project demonstrating the skills and workflow expected in an entry-level Data Analyst role.

## 13. Disclaimer

This project was developed for educational and portfolio demonstration purposes using simulated data. All reported figures are derived from the available project datasets and should not be treated as actual VELOOP business results.