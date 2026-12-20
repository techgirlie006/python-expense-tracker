import csv
from datetime import datetime
from pathlib import Path

FILE_PATH = Path("expenses.csv")

def initialize_file():
    if not FILE_PATH.exists():
        with open(FILE_PATH, mode="w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["Date","Category","Description","Amount"])


def add_expense():
    category = input("Category(e.g., Food, Transport, Data): ").strip().title()
    description = input("Description: ").strip()

    while True:
        try:
            amount = float(input("Amount: "))
            if amount <= 0:
                print("Please enter a positive number.")
                continue
            break
        except ValueError:
            print("Invalid input. Please enter a numeric amount.")

    date_str = datetime.now().strftime("%Y-%m-%d %H:%M")

    with open(FILE_PATH, mode="a", newline="", encoding="utf-8") as file:
        writer = csv .writer(file)
        writer.writerow([date_str, category, description, f"{amount:.2f}"])

    print(f"Saved: {category} - {description} ({amount:.2f})\n")

def view_summary():
    if not FILE_PATH.exists():
        print("No expenses recorded yet.\n")
        return

    total = 0.0
    category_totals = {}

    with open(FILE_PATH, mode="r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        rows = list(reader)

        if not rows:
            print("No expenses recorded yet.\n")
            return

        print("\n--- Recent Expenses ---")
        for row in rows:
            amount = float(row["Amount"])
            total += amount
            cat = row["Category"]
            category_totals[cat] = category_totals.get(cat, 0.0) + amount
            print(f"{row['Date']} | {cat}: {row['Description']} - {amount:.2f}")

    print("\n--- Spending by Category ---")
    for cat, cat_total in category_totals.items():
        print(f"{cat}: {cat_total:2f}")
    print(f"Total Spent: {total:.2f}\n")

def main():
    initialize_file()
    while True:
        print("1. Add Expense")
        print("2. View Summary")
        print("3. Exit")
        choice = input("Choose an option (1-3): ").strip()

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_summary()
        elif choice =="3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Enter 1, 2, or 3.\n")


if __name__ == "__main__":
    main()