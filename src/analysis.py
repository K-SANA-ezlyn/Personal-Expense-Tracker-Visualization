import pandas as pd


def clean_data(df):
    """
    Clean and preprocess data.
    """

    # Remove duplicates
    df.drop_duplicates(inplace=True)

    # Convert date column
    df["Date"] = pd.to_datetime(df["Date"])

    # Create Month column
    df["Month"] = df["Date"].dt.strftime("%B")

    return df


def category_analysis(df):
    """
    Category-wise spending analysis.
    """

    category_expense = df.groupby("Category")["Amount"].sum()

    return category_expense


def monthly_analysis(df):
    """
    Monthly spending analysis.
    """

    monthly_expense = df.groupby("Month")["Amount"].sum()

    return monthly_expense


def payment_method_analysis(df):
    """
    Payment method analysis.
    """

    payment_expense = df.groupby("Payment_Method")["Amount"].sum()

    return payment_expense


def daily_spending_analysis(df):
    """
    Daily spending analysis.
    """

    daily_expense = df.groupby("Date")["Amount"].sum()

    return daily_expense


def highest_spending_category(category_expense):
    """
    Find highest spending category.
    """

    return category_expense.idxmax()


def total_spending(df):
    """
    Calculate total spending.
    """

    return df["Amount"].sum()


def average_daily_spending(df):
    """
    Calculate average daily spending.
    """

    return df["Amount"].mean()