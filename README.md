# monthly-expense-tracker
Python and pandas app for tracking monthly income and expenses, with category summaries and spending analysis
# Monthly Expense Tracker

A simple command-line application in Python for tracking personal income and expenses. It stores transactions in a CSV file, shows monthly summaries by category, and analyzes your spending.

## Features

- Add income and expense transactions with date, category, amount and optional description
- Input validation (date format, transaction type, non-empty category, positive amount)
- Monthly summary of totals per category
- Spending analysis: shows the category you spend the most on and your overall balance
- Data stored in a plain CSV file, so it is easy to read and edit

## Tech Stack

- Python 3
- pandas

## Project Structure

```
monthly-expense-tracker/
├── main.py           # Command-line menu and user input
├── transaction.py    # Transaction class with validation
├── records.py        # Saving, loading and analyzing data
└── expenses.csv      # Sample data
```

## Getting Started

1. Clone the repository:

```bash
git clone https://github.com/YOUR-USERNAME/monthly-expense-tracker.git
cd monthly-expense-tracker
```

2. Install the dependency:

```bash
pip install pandas
```

3. Run the application:

```bash
python main.py
```

## Usage

When you start the program, you will see a menu:

```
1. Add
2. Summary
3. Analysis
0. Exit
```

- **Add:** enter the date (`YYYY-MM-DD`), type (`income` or `expense`), category, amount and an optional description.
- **Summary:** enter a month (`YYYY-MM`) to see the total amount per category for that month.
- **Analysis:** shows the category with the highest spending and your total balance (income minus expenses).

## Data Format

Transactions are stored in `expenses.csv` with the following columns:

| Column      | Description                          | Example           |
|-------------|--------------------------------------|-------------------|
| date        | Transaction date (`YYYY-MM-DD`)      | 2026-11-11        |
| type        | `income` or `expense`                | expense           |
| category    | Transaction category                 | clothing          |
| amount      | Positive number                      | 89.90             |
| description | Optional note                        | Winter jacket     |

The repository includes sample data for October and November 2026.

## Possible Improvements

- Separate income and expenses in the monthly summary
- Delete or edit existing transactions
- Charts for spending by category
- Unit tests for the `Transaction` class

## Author

Kemir Hubanić
