import matplotlib.pyplot as plt
import seaborn as sns


sns.set(style="whitegrid")


def category_chart(category_expense):

    plt.figure(figsize=(8, 5))

    category_expense.plot(kind="bar")

    plt.title("Category-wise Spending")
    plt.xlabel("Category")
    plt.ylabel("Amount")

    plt.tight_layout()

    plt.savefig("outputs/category_chart.png")

    plt.close()

    print("Category chart saved.")


def monthly_chart(monthly_expense):

    plt.figure(figsize=(8, 5))

    monthly_expense.plot(marker='o')

    plt.title("Monthly Spending Trend")
    plt.xlabel("Month")
    plt.ylabel("Amount")

    plt.tight_layout()

    plt.savefig("outputs/monthly_trend.png")

    plt.close()

    print("Monthly trend chart saved.")


def payment_chart(payment_expense):

    plt.figure(figsize=(7, 7))

    payment_expense.plot(
        kind="pie",
        autopct='%1.1f%%'
    )

    plt.title("Payment Method Usage")

    plt.ylabel("")

    plt.tight_layout()

    plt.savefig("outputs/payment_method_chart.png")

    plt.close()

    print("Payment method chart saved.")


def daily_spending_chart(daily_expense):

    plt.figure(figsize=(10, 5))

    daily_expense.plot(marker='o')

    plt.title("Daily Spending Trend")
    plt.xlabel("Date")
    plt.ylabel("Amount")

    plt.tight_layout()

    plt.savefig("outputs/daily_spending.png")

    plt.close()

    print("Daily spending chart saved.")