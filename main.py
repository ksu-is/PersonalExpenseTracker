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
            print("Income feature coming soon.")
        elif choice == "2":
            print("Expense feature coming soon.")
        elif choice == "3":
            print("Balance feature coming soon.")
        elif choice == "4":
            print("Spending summary coming soon.")
        elif choice == "5":
            print("Thank you for using Expense Tracker!")
            break
        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    main()
