from datetime import datetime

class Transaction:
    def __init__(self, date, type, category, amount, description=""):
        try:
            datetime.strptime(date, "%Y-%m-%d")
        except ValueError:
            raise ValueError("Date must be in YYYY-MM-DD format.")

        if type not in ("income", "expense"):
            raise ValueError("Type must be 'income' or 'expense'.")
        if not category.strip():
            raise ValueError("Category must not be empty.")

        try:
            amount = float(amount)
        except ValueError:
            raise ValueError("Amount must be a number.")
        if amount <= 0:
            raise ValueError("Amount must be greater than 0.")

        self.date = date
        self.type = type
        self.category = category.strip()
        self.amount = amount
        self.description = description