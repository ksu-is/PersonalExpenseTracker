income_records = []
expense_records = []


def add_income():
    try:
        amount = float(input("Enter income amount: $"))

        if amount <= 0:
            print("Amount must be greater than zero.")
            return

        source = input("Enter income source: ")

        income_records.append({
            "amount": amount,
            "source": source
        })

        print(f"Income of ${amount:.2f} added successfully.")

    except ValueError:
        print("Please enter a valid amount.")


def add_expense():
    try:
        amount = float(input("Enter expense amount: $"))

        if amount <= 0:
            print("Amount must be greater than zero.")
            return

        category = input("Enter expense category: ")
        description = input("Enter expense description: ")

        expense_records.append({
            "amount": amount,
            "category": category,
            "description": description
        })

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

def display_menu():
    print("\n===== Personal Expense Tracker =====")
    print("1. Add Income")
    print("2. Add Expense")
    print("3. View Balance")
    print("4. View Spending Summary")
    print("5. Exit")


def main():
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
            print("Spending summary coming soon.")
        elif choice == "5":
            print("Thank you for using Expense Tracker!")
            break
        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    main()
