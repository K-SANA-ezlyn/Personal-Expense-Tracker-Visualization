from src.data_loader import (
    create_folders,
    create_synthetic_dataset,
    load_data
)

from src.analysis import (
    clean_data,
    category_analysis,
    monthly_analysis,
    payment_method_analysis,
    daily_spending_analysis,
    highest_spending_category,
    total_spending,
    average_daily_spending
)

from src.visualization import (
    category_chart,
    monthly_chart,
    payment_chart,
    daily_spending_chart
)

from src.report_generator import generate_report


# Create folders
create_folders()

# Create dataset
create_synthetic_dataset()

# Load dataset
df = load_data()

# Clean data
df = clean_data(df)

# Analysis
category_expense = category_analysis(df)

monthly_expense = monthly_analysis(df)

payment_expense = payment_method_analysis(df)

daily_expense = daily_spending_analysis(df)

highest_category = highest_spending_category(category_expense)

total = total_spending(df)

average = average_daily_spending(df)

# Print Results
print("\nCategory-wise Expense:")
print(category_expense)

print("\nMonthly Expense:")
print(monthly_expense)

print("\nPayment Method Analysis:")
print(payment_expense)

print(f"\nHighest Spending Category: {highest_category}")

print(f"\nTotal Spending: ₹{total}")

print(f"\nAverage Daily Spending: ₹{average:.2f}")

# Visualizations
category_chart(category_expense)

monthly_chart(monthly_expense)

payment_chart(payment_expense)

daily_spending_chart(daily_expense)

# Generate Report
generate_report(
    total,
    average,
    highest_category
)

print("\nProject executed successfully.")