# Expense Tracker with CSV Files

A Python-based, menu-driven expense tracker that stores expenses in CSV format, calculates spending summaries, and imports messy CSV files with data validation and error reporting.

**Internship Task:** Workora Python Development Internship - Task 2

## Features

- Add expenses with date, category, amount, and note.
- Save expenses permanently in a CSV file.
- Display the last 10 expenses.
- Calculate spending totals by category and month.
- Accept different date formats.
- Parse amounts such as Rs 1,580 and INR 200.
- Correct common category spelling mistakes.
- Import messy CSV files.
- Skip invalid and duplicate records with clear reasons.

## Technologies Used

- Python
- CSV module
- DateTime module
- Regular Expressions
- pathlib
- VS Code

## Project Structure

    starter/
    ├── data/
    │   └── python_expenses_messy_v1.csv
    ├── expenses.py
    ├── tracker.py
    ├── expenses.csv
    ├── check.py
    ├── README.md
    └── .gitignore

## Requirements

- Python 3.10 or newer.
- No external Python packages required.

## How to Run

Run the following command in the terminal:

    python tracker.py

## Menu Options

| Option | Function |
|---|---|
| 1 | Add an expense |
| 2 | Show the last 10 expenses |
| 3 | Totals by category |
| 4 | Totals by month |
| 5 | Import a messy CSV file |
| 0 | Quit |

## Testing Results

All 15 automated checks passed.

### CSV Import Results

| Description | Records |
|---|---:|
| Total records | 237 |
| Successfully imported | 217 |
| Skipped records | 20 |
| Blank amounts | 11 |
| Invalid N/A amounts | 5 |
| Duplicate records | 4 |

### Expense Summary

**Total expenses: Rs 236,905.00**

| Month | Total |
|---|---:|
| August 2026 | Rs 61,250.00 |
| September 2026 | Rs 54,635.00 |
| October 2026 | Rs 59,320.00 |
| November 2026 | Rs 61,700.00 |

Manual testing was also performed for expense display, category totals, monthly totals, and CSV importing.

## Screenshots

- screenshot-menu.png - Expense tracker menu.
- screenshot.png - Spending summary.

## Learning Outcomes

Through this project, I practised Python file handling, CSV operations, data validation, exception handling, and modular programming. I learned how to clean inconsistent input data, identify duplicate records, and generate useful expense summaries.

## Author

Workora Python Development Internship