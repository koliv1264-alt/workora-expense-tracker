import csv
import math
import re
from pathlib import Path
from datetime import datetime

FIELDS = ["date", "category", "amount", "note"]

CATEGORIES = [
    "Food", "Groceries", "Travel", "Bills",
    "Health", "Rent", "Shopping", "Entertainment"
]

CATEGORY_FIXES = {
    "fod": "Food",
    "foods": "Food",
    "grocery": "Groceries",
    "grocries": "Groceries",
    "travl": "Travel",
    "transport": "Travel",
    "transportation": "Travel",
    "utilities": "Bills",
    "bill": "Bills",
    "medical": "Health",
    "shoping": "Shopping",
    "entertainmnt": "Entertainment"
}

DATE_FORMATS = ["%Y-%m-%d", "%d/%m/%Y", "%d %b %Y"]


def parse_amount(value):
    if value is None or not str(value).strip():
        raise ValueError("amount is blank")

    original = str(value).strip()
    text = re.sub(r"^(rs\.?|inr)\s*", "", original, flags=re.IGNORECASE)
    text = text.replace(",", "").strip()

    try:
        amount = float(text)
    except ValueError:
        raise ValueError(f"amount {original!r} is not a number")

    if not math.isfinite(amount) or amount <= 0:
        raise ValueError("amount must be more than 0")

    return round(amount, 2)


def parse_date(value):
    text = str(value).strip()

    if not text:
        raise ValueError("date is blank")

    for date_format in DATE_FORMATS:
        try:
            return datetime.strptime(text, date_format).date().isoformat()
        except ValueError:
            continue

    raise ValueError("date is invalid or uses an unknown format")


def clean_category(value):
    text = str(value).strip()

    if not text:
        raise ValueError("category is blank")

    key = text.lower()
    category = CATEGORY_FIXES.get(key)

    if category is None:
        category = next(
            (item for item in CATEGORIES if item.lower() == key),
            None
        )

    if category not in CATEGORIES:
        raise ValueError("category is not a valid category")

    return category


def check_row(row):
    cleaned = {}

    try:
        cleaned["date"] = parse_date(row.get("date", ""))
        cleaned["category"] = clean_category(row.get("category", ""))
        cleaned["amount"] = parse_amount(row.get("amount", ""))
        cleaned["note"] = str(row.get("note", "")).strip()
        return cleaned, None

    except ValueError as error:
        return None, str(error)


def copy_key(row):
    return (
        str(row["date"]),
        str(row["category"]).strip().lower(),
        round(float(row["amount"]), 2),
        str(row.get("note", "")).strip().lower()
    )


def save_expense(path, expense):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)

    write_header = not path.exists() or path.stat().st_size == 0

    with path.open("a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)

        if write_header:
            writer.writeheader()

        writer.writerow({
            "date": expense["date"],
            "category": expense["category"],
            "amount": f'{float(expense["amount"]):.2f}',
            "note": expense.get("note", "")
        })


def load_expenses(path):
    path = Path(path)

    if not path.exists():
        return []

    with path.open("r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        expenses = []

        for row in reader:
            item = dict(row)
            item["amount"] = float(item["amount"])
            expenses.append(item)

        return expenses


def totals_by_category(expenses):
    totals = {}

    for expense in expenses:
        category = expense["category"]
        totals[category] = totals.get(category, 0) + float(expense["amount"])

    return dict(sorted(
        ((key, round(value, 2)) for key, value in totals.items()),
        key=lambda item: (-item[1], item[0])
    ))


def totals_by_month(expenses):
    totals = {}

    for expense in expenses:
        month = str(expense["date"])[:7]
        totals[month] = totals.get(month, 0) + float(expense["amount"])

    return dict(sorted(
        (key, round(value, 2)) for key, value in totals.items()
    ))


def import_rows(source, existing_expenses):
    existing_keys = {
        copy_key(row) for row in existing_expenses
    }

    seen_keys = set(existing_keys)
    imported = []
    skipped = []

    with open(source, "r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        for line_number, row in enumerate(reader, start=2):
            cleaned, error = check_row(row)

            if error:
                skipped.append((line_number, error))
                continue

            key = copy_key(cleaned)

            if key in existing_keys:
                skipped.append(
                    (line_number, "already in the expenses file")
                )
                continue

            if key in seen_keys:
                skipped.append(
                    (line_number, "copy of an earlier row")
                )
                continue

            imported.append(cleaned)
            seen_keys.add(key)

    return imported, skipped
