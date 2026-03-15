# Personal Expense Tracker

A simple Python application to track your personal expenses. Perfect for learning Python and managing your budget!

## Features

- Add expenses with amount, category, and date
- View monthly spending summaries with category breakdowns
- View all expenses sorted by date
- Automatic data saving to JSON file
- Simple command-line interface

## Requirements

- Python 3.6 or higher (no additional packages needed)

## How to Run

1. Open a terminal or command prompt
2. Navigate to the project folder:
   ```bash
   cd "XXX"
   ```

3. Run the application:
   ```bash
   python3 expense_tracker.py
   ```

## How to Use

### Adding an Expense

1. Select option `1` from the main menu
2. Enter the amount (e.g., 25.50)
3. Enter the category (e.g., Food, Transport, Entertainment)
4. Enter the date in YYYY-MM-DD format, or press Enter to use today's date
5. The expense will be automatically saved!

### Viewing Monthly Summary

1. Select option `2` from the main menu
2. Enter the month in YYYY-MM format (e.g., 2026-03), or press Enter for the current month
3. See a breakdown of spending by category with percentages

### Viewing All Expenses

1. Select option `3` from the main menu
2. See all your expenses listed by date, with the total amount spent

## Data Storage

All expenses are saved in `expenses.json` in the same folder as the application. This file is automatically created and updated whenever you add an expense.

## Example Usage

```
--- Add New Expense ---
Enter amount ($): 12.50
Enter category (e.g., Food, Transport, Entertainment): Food
Enter date (YYYY-MM-DD) or press Enter for today: 
✓ Added expense: $12.50 for Food on 2026-03-14
```

```
--- Monthly Spending Summary ---
Enter month (YYYY-MM) or press Enter for current month: 2026-03

📊 Summary for 2026-03
----------------------------------------
Food                : $  125.50 (45.2%)
Transport           : $   80.00 (28.8%)
Entertainment       : $   72.00 (26.0%)
----------------------------------------
TOTAL               : $  277.50

Total expenses: 15
```

## Tips for Grade 11 Students

This project demonstrates several important programming concepts:

- **Classes and Objects**: The `ExpenseTracker` class organizes all the functionality
- **File I/O**: Reading and writing JSON data to persist information
- **Data Structures**: Using lists and dictionaries to store expenses
- **Date/Time Handling**: Working with the `datetime` module
- **User Input Validation**: Ensuring users enter valid data
- **Loops and Conditionals**: Controlling program flow