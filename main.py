import csv
import os
import math

income_records = []
expense_records = []


def save_records():
    with open("transactions.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Type", "Amount", "Category", "Description"])

        for record in income_records:
            writer.writerow([
                "Income",
                record["amount"],
                record["source"],
                ""
            ])

        for record in expense_records:
            writer.writerow([
                "Expense",
                record["amount"],
                record["category"],
                record["description"]
            ])


def load_records():
    if not os.path.exists("transactions.csv"):
        return

    with open("transactions.csv", "r", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            if row["Type"] == "Income":
                income_records.append({
                    "amount": float(row["Amount"]),
                    "source": row["Category"]
                })

            elif row["Type"] == "Expense":
                expense_records.append({
                    "amount": float(row["Amount"]),
                    "category": row["Category"],
                    "description": row["Description"]
                })


def add_income():
    try:
        amount = float(input("Enter income amount: $"))

        if not math.isfinite(amount) or amount <= 0:
            print("Amount must be greater than zero and finite.")
            return

        source = input("Enter income source: ")

        income_records.append({
            "amount": amount,
            "source": source
        })

        save_records()
        print(f"Income of ${amount:.2f} added successfully.")

    except ValueError:
        print("Please enter a valid amount.")


def add_expense():
    try:
        amount = float(input("Enter expense amount: $"))

        if not math.isfinite(amount) or amount <= 0:
            print("Amount must be greater than zero and finite.")
            return

        category = input("Enter expense category: ")
        description = input("Enter expense description: ")

        expense_records.append({
            "amount": amount,
            "category": category,
            "description": description
        })

        save_records()
        print(f"Expense of ${amount:.2f} added successfully.")

    except ValueError:
        print("Please enter a valid amount.")


def view_balance():
    total_income = sum(record["amount"] for record in income_records)
    total_expenses = sum(record["amount"] for record in expense_records)
    balance = total_income - total_expenses

    print("\n===== Account Balance =====")
    print(f"Total Income: ${total_income:.2f}")
    print(f"Total Expenses: ${total_expenses:.2f}")
    print(f"Remaining Balance: ${balance:.2f}")

def view_summary():
    if not expense_records:
        print("No expenses recorded yet.")
        return

    categories = {}

    for record in expense_records:
        category = record["category"].strip().title()
        amount = record["amount"]

        if category in categories:
            categories[category] += amount
        else:
            categories[category] = amount

    print("\n===== Spending Summary =====")

    for category, amount in categories.items():
        print(f"{category}: ${amount:.2f}")

    total = sum(categories.values())
    print(f"Total Spending: ${total:.2f}")
def display_menu():
    print("\n===== Personal Expense Tracker =====")
    print("1. Add Income")
    print("2. Add Expense")
    print("3. View Balance")
    print("4. View Spending Summary")
    print("5. Exit")


def main():
    load_records()

    while True:
        display_menu()
        choice = input("Select an option: ")

        if choice == "1":
            add_income()
        elif choice == "2":
            add_expense()
        elif choice == "3":
            view_balance()
        elif choice == "4":
                view_summary()
        elif choice == "5":
            print("Thank you for using Expense Tracker!")
            break
        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    main()
