import pandas as pd


def generate_report(
    total_spending,
    average_spending,
    highest_category
):
    """
    Generate summary report.
    """

    report = pd.DataFrame({

        "Metric": [
            "Total Spending",
            "Average Daily Spending",
            "Highest Spending Category"
        ],

        "Value": [
            total_spending,
            average_spending,
            highest_category
        ]
    })

    report.to_csv(
        "reports/monthly_report.csv",
        index=False
    )

    print("Report generated successfully.")