import os
import pandas as pd


FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "expenses.csv")
# FILE = "expenses.csv"
COLUMNS = ["date", "type", "category", "amount", "description"]

def add_transaction(t, file=FILE):
    row = pd.DataFrame([vars(t)])
    row.to_csv(file, mode="a", index=False, header=not os.path.exists(file))

def load(file=FILE):
    if not os.path.exists(file):
        return pd.DataFrame(columns=COLUMNS)
    return pd.read_csv(file, skipinitialspace=True)

def filter_month(df, month):
    return df[df["date"].str[:7] == month]

def monthly_summary(month):
    df = filter_month(load(), month)
    if df.empty:
        print("No data for that month.")
        return
    print(df.groupby("category")["amount"].sum())

def analysis():
    df = load()
    expenses = df[df["type"] == "expense"]
    if expenses.empty:
        print("No expenses.")
        return

    by_category = expenses.groupby("category")["amount"].sum()
    category = by_category.idxmax()
    print(f"You spend the most on: {category} ({by_category[category]:.2f})")

    income = df[df["type"] == "income"]["amount"].sum()
    balance = income - expenses["amount"].sum()
    print(f"Balance: {balance:.2f}")