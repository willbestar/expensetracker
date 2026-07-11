import csv
from datetime import datetime

FILE_NAME = "expenses.csv"

def init_file():
    try:
        with open(FILE_NAME, "x", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Date", "Category", "Description", "Amount"])
    except FileExistsError:
        pass

def add_expense(category, description, amount):
    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([datetime.now().strftime("%Y-%m-%d"), category, description, amount])
    print("Expense added successfully!")

def view_expenses():
    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        for i, row in enumerate(reader):
            print(f"{i}: {row}")

def edit_expense(index, category=None, description=None, amount=None):
    rows = []
    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        rows = list(reader)

    if index < 1 or index >= len(rows):
        print("Invalid index!")
        return

    # Update fields if provided
    if category: rows[index][1] = category
    if description: rows[index][2] = description
    if amount: rows[index][3] = str(amount)

    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerows(rows)
    print("Expense updated successfully!")

def remove_expense(index):
    rows = []
    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        rows = list(reader)

    if index < 1 or index >= len(rows):
        print("Invalid index!")
        return

    removed = rows.pop(index)

    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerows(rows)
    print(f"Removed expense: {removed}")

# Example usage
if __name__ == "__main__":
    init_file()
    add_expense("Food", "Lunch", 5.50)
    add_expense("Transport", "Bus fare", 1.20)
    print("\nAll Expenses:")
    view_expenses()
    edit_expense(1, description="Lunch with friends", amount=7.00)
    remove_expense(2)
    print("\nUpdated Expenses:")
    view_expenses()
