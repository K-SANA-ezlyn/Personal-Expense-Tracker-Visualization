import pandas as pd
import os


def create_folders():
    """
    Create required project folders automatically.
    """

    folders = ["data", "outputs", "reports"]

    for folder in folders:
        os.makedirs(folder, exist_ok=True)


def create_synthetic_dataset():
    """
    Create synthetic expense dataset.
    """

    expense_data = {
        "Date": [
            "2026-01-01",
            "2026-01-02",
            "2026-01-03",
            "2026-01-04",
            "2026-01-05",
            "2026-02-01",
            "2026-02-03",
            "2026-02-10",
            "2026-03-01",
            "2026-03-05"
        ],

        "Category": [
            "Food",
            "Travel",
            "Shopping",
            "Bills",
            "Entertainment",
            "Food",
            "Travel",
            "Shopping",
            "Bills",
            "Food"
        ],

        "Amount": [
            250,
            120,
            1500,
            2000,
            800,
            300,
            150,
            2200,
            1800,
            400
        ],

        "Payment_Method": [
            "UPI",
            "Cash",
            "Card",
            "UPI",
            "Card",
            "Cash",
            "UPI",
            "Card",
            "Net Banking",
            "UPI"
        ],

        "Description": [
            "Lunch",
            "Bus Fare",
            "Clothes",
            "Electricity Bill",
            "Movie",
            "Dinner",
            "Taxi",
            "Shoes",
            "Internet Bill",
            "Snacks"
        ]
    }

    df = pd.DataFrame(expense_data)

    df.to_csv("data/expenses.csv", index=False)

    print("Synthetic dataset created successfully.")


def load_data():
    """
    Load expense dataset.
    """

    file_path = "data/expenses.csv"

    df = pd.read_csv(file_path)

    return df