# Customer Churn Analysis

## Overview

This project analyzes customer churn behavior using the Telco Customer Churn dataset. The objective is to identify patterns and factors that contribute to customer attrition through data cleaning, exploratory data analysis (EDA), and visualization.

The analysis helps businesses understand customer behavior and make data-driven decisions to improve customer retention.

---

## Objectives

- Analyze customer churn distribution.
- Identify the impact of contract types on churn.
- Examine payment methods and churn behavior.
- Study customer tenure and churn relationship.
- Analyze monthly charges and customer retention.
- Evaluate churn among senior citizens.
- Explore the effect of internet service types on churn.
- Generate insights using visualizations.

---

## Dataset

**Dataset:** Telco Customer Churn Dataset

The dataset contains customer demographic information, account details, service subscriptions, billing information, and churn status.

Key features include:

- Gender
- Senior Citizen
- Tenure
- Contract Type
- Payment Method
- Internet Service
- Monthly Charges
- Total Charges
- Churn

---

## Technologies Used

- Python
- Pandas
- Matplotlib
- Seaborn

---

## Project Structure

```text
Customer-Churn-Analysis/
│
├── data/
│   └── WA_Fn-UseC_-Telco-Customer-Churn.csv
│
├── images/
│   ├── churn_count.png
│   ├── contract_churn.png
│   ├── payment_method_churn.png
│   ├── gender_churn.png
│   ├── senior_citizen_churn.png
│   ├── internet_service_churn.png
│   ├── tenure_vs_churn.png
│   ├── monthly_charges_vs_churn.png
│   ├── total_charges_distribution.png
│   └── correlation_heatmap.png
│
├── churn_analysis.py
├── requirements.txt
└── README.md