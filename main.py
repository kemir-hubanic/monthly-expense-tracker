from transaction import Transaction
from records import add_transaction, monthly_summary, analysis


def enter_transaction():
    while True:
        try:
            date = input("Date (YYYY-MM-DD): ")
            type = input("Type (income/expense): ")
            category = input("Category: ")
            amount = input("Amount: ")
            description = input("Description (can be empty): ")
            t = Transaction(date, type, category, amount, description)
            add_transaction(t)
            print("Transaction saved.")
            return
        except ValueError as e:
            print(f"Error: {e} Try again.")

def main():
    while True:
        print("\n1. Add\n2. Summary\n3. Analysis\n0. Exit")
        choice = input("Choice: ")

        if choice == "1":
            enter_transaction()
        elif choice == "2":
            month = input("Month (YYYY-MM): ")
            monthly_summary(month)
        elif choice == "3":
            analysis()
        elif choice == "0":
            break
        else:
            print("Unknown option.")

if __name__ == "__main__":
    main()