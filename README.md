# Apple Notes Expenses Tracker

A lightweight Python script that generates a daily expense tracking note in Apple Notes, using the built-in **Math Notes** feature for automatic totals.

## What it does

Given a trip name and number of days, it creates a structured note in Apple Notes with expense fields for each day:

- Breakfast
- Taxi (morning)
- Lunch
- Snack
- Taxi (evening)
- Dinner
- Hotel

Each field is a named Math Notes variable (e.g. `DayABreakfast`), so you can fill in amounts and the **Grand Total** at the bottom updates automatically.

## Requirements

- macOS with Apple Notes
- Python 3 (stdlib only — no dependencies)

## Usage

Edit the last line of `main.py` with your trip name and number of days:

```python
generate_expense_template("Netherlands_20260519", days=4)
```

The trip identifier follows the format `NAME_YYYYMMDD`, where the date is the start of the trip. Underscores in the name are converted to spaces in the note title.

Then run:

```bash
python main.py
```

A new note will appear in Apple Notes titled something like:

```
Netherlands Expenses — May 19, 2026
```

## Notes

- Supports up to 26 days (one letter per day, A–Z)
- The note is created in your default Notes account
