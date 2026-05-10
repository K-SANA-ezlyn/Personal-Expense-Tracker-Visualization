# Personal Expense Tracker with Data Visualization

## Project Overview

The Personal Expense Tracker is a Python-based financial analytics project that helps users track, analyze, and visualize expenses.

This project demonstrates:
- Data analysis
- Data cleaning
- Financial reporting
- Visualization
- Dashboard development
- Automation using Python

The application allows users to:
- Store expense records
- Analyze spending patterns
- Generate visual reports
- Visualize monthly and category-wise expenses
- Export reports automatically

---

# Industry Relevance

This project is relevant for:

- Python Developer roles
- Data Analyst roles
- Business Analyst roles
- Financial Analytics roles
- Automation Engineer roles

Core concepts covered:
- ETL workflow
- Data preprocessing
- Exploratory Data Analysis (EDA)
- Visualization
- Reporting automation
- Dashboard development

---

# Features

## Expense Management
- Manual expense tracking
- CSV-based data storage
- Synthetic dataset generation

## Data Analysis
- Category-wise analysis
- Monthly trend analysis
- Payment method analysis
- Average spending calculation
- Highest spending category detection

## Visualization
- Category-wise bar chart
- Monthly spending trend chart
- Payment method pie chart
- Daily spending trend graph

## Reporting
- Automated CSV report generation
- Summary insights

## Dashboard
- Streamlit interactive dashboard

---

# Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming |
| Pandas | Data analysis |
| NumPy | Numerical operations |
| Matplotlib | Visualization |
| Seaborn | Advanced visualization |
| Streamlit | Dashboard UI |
| CSV | Data storage |

---

# Project Architecture

```text
Expense Input
      ↓
CSV Storage
      ↓
Data Cleaning
      ↓
Data Analysis
      ↓
Visualization
      ↓
Report Generation
      ↓
Dashboard Display
```

---

# Folder Structure

```text
Personal-Expense-Tracker-Visualization/
│
├── data/
│   └── expenses.csv
│
├── outputs/
│   ├── category_chart.png
│   ├── monthly_trend.png
│   ├── payment_method_chart.png
│   └── daily_spending.png
│
├── reports/
│   └── monthly_report.csv
│
├── src/
│   ├── data_loader.py
│   ├── analysis.py
│   ├── visualization.py
│   └── report_generator.py
│
├── images/
│   └── dashboard.png
│
├── app.py
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

# Installation Guide

## Step 1: Install Python

Download Python from:
https://www.python.org/downloads/

---

## Step 2: Install Required Libraries

```bash
pip install pandas numpy matplotlib seaborn streamlit
```

---

# How to Run Project

## Run Main Application

```bash
python main.py
```

This will:
- Create synthetic dataset
- Analyze expenses
- Generate charts
- Export reports

---

## Run Streamlit Dashboard

```bash
streamlit run app.py
```

---

# Output Generated

## Charts

The following charts are automatically generated inside the `outputs/` folder:

- Category-wise spending chart
- Monthly spending trend
- Payment method analysis
- Daily spending trend

## Reports

Generated inside `reports/`:
- monthly_report.csv

---

# Sample Insights

Example outputs:
- Highest spending category
- Average daily spending
- Total monthly expenses
- Most used payment method


# Learning Outcomes

Through this project, I learned:

- Python project structuring
- Data cleaning techniques
- Financial data analysis
- Data visualization
- Streamlit dashboard development
- Automated reporting
- GitHub project management

---

# Future Improvements

Possible future enhancements:
- SQLite database integration
- Budget alerts
- Machine learning categorization
- Predictive analytics
- User authentication
- Cloud deployment

---

# Author

Khadeejath Sana

---

