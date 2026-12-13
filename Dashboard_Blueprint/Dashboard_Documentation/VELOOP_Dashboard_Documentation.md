# VELOOP Rewards Analytics – Power BI Dashboard Documentation

## 1. Project Overview

The VELOOP Rewards Analytics Dashboard is a seven-page Power BI report developed to analyze simulated user, engagement, feature, reward, task, referral, wallet, and data quality information.

The dashboard helps understand user activity, product engagement, feature performance, reward-related activity, and the overall readiness of the available data.

**Important:** This project uses simulated data and does not represent actual VELOOP business performance.

## 2. Dashboard Pages

### Page 1 – Executive Overview
Provides a high-level summary of the platform's user activity and engagement.

Key metrics include:
- Total Registered Users: 1,000
- Total Active Users: 984
- Total Sessions: 7,913
- Total Feature Events: 35,704

### Page 2 – User Analytics
Examines user characteristics, acquisition information, and user activity patterns.

### Page 3 – Engagement Analytics
Analyzes user engagement through sessions, daily activity, active days, and session behavior.

### Page 4 – Feature Performance
Examines feature usage, event performance, and feature-level success and failure patterns.

### Page 5 – Rewards and Tasks
Analyzes reward activities and task completion.

Key metrics include:
- Total Task Records: 9,846
- Completed Tasks: 5,627
- Abandoned Tasks: 2,051
- Failed Tasks: 1,520
- Pending Tasks: 648
- Total Reward Activities: 18,834
- Reward Success Events: 8,765

### Page 6 – Referral and Wallet
Examines referral activity and wallet-related events.

Key metrics include:
- Total Referral Events: 2,521
- Total Wallet Events: 2,172

### Page 7 – Data Quality and Coverage
Summarizes the coverage of the available datasets and provides an overview of the data used in the analysis.

Key metrics include:
- Total Users in Dataset: 1,000
- Total Active Users: 984
- Total Daily Activity Records: 6,667
- Total Feature Events: 35,704
- Total Task Records: 9,846

## 3. Data Sources

The dashboard uses cleaned datasets and supporting analytical tables prepared during the project.

Main data sources include:
- Cleaned user data
- Cleaned event data
- Daily activity records
- Feature event records
- Task activity records
- Reward and XP activity records
- Referral activity records
- Wallet activity records
- Session and milestone records

## 4. Tools and Technologies

- Microsoft Power BI – Dashboard development and visualization
- Microsoft Excel – Data review, validation, and KPI documentation
- Python – Data cleaning, quality checks, and analysis
- Git and GitHub – Version control and project hosting

## 5. Data Limitations

The analysis has certain limitations:

- The datasets are simulated and are not production data.
- Some source fields contain missing values.
- Some milestone records do not have matching session identifiers.
- Certain wallet and referral business details are not available at transaction level.
- Repeat activity is not equivalent to formal D1, D7, or D30 cohort retention.
- Some session and daily activity counts require interpretation based on their source definitions.

These limitations should be considered when interpreting dashboard results.

## 6. Project Outcome

The seven-page dashboard provides a consolidated view of user activity, engagement, feature performance, rewards, tasks, referrals, wallet events, and data coverage.

It demonstrates an end-to-end analytics workflow involving data preparation, validation, KPI development, data modeling, visualization, and reporting.

## 7. Disclaimer

This dashboard was developed for learning and portfolio demonstration purposes using simulated VELOOP Rewards data. The results should not be interpreted as actual company performance or official business reporting.