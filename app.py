import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("Personal Expense Tracker Dashboard")

df = pd.read_csv("data/expenses.csv")

st.subheader("Expense Dataset")
st.dataframe(df)

category_expense = df.groupby("Category")["Amount"].sum()

st.subheader("Category-wise Spending")

fig, ax = plt.subplots()

category_expense.plot(kind="bar", ax=ax)

st.pyplot(fig)

monthly_expense = df.groupby(df["Date"])["Amount"].sum()

st.subheader("Daily Expense Trend")

fig2, ax2 = plt.subplots()

monthly_expense.plot(ax=ax2)

st.pyplot(fig2)