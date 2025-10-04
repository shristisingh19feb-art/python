#name:shristi singh 
#date:4 oct 2025
#lab title:expense tracker app
print("Welcome to the Expense Tracker App!"
      "\nYou can add, view, and delete your expenses.")
expenses = []
def add_expense():
    date = input("Enter the date (YYYY-MM-DD): ")
    amount = float(input("Enter the amount: "))
    category = input("Enter the category (e.g., Food, Transport): ")
    description = input("Enter a description: ")
    expense = {
        "date": date,
        "amount": amount,
        "category": category,
        "description": description
    }
    expenses.append(expense)
    print("Expense added successfully!")
def view_expenses():
    if not expenses:
        print("No expenses recorded.")
        return
    print("\nYour Expenses:")
    for idx, expense in enumerate(expenses, start=1):
        print(f"{idx}. Date: {expense['date']}, Amount: ${expense['amount']:.2f}, "
              f"Category: {expense['category']}, Description: {expense['description']}")
def delete_expense():
    view_expenses()
    if not expenses:
        return
    try:
        idx = int(input("Enter the expense number to delete: ")) - 1
        if 0 <= idx < len(expenses):
            removed_expense = expenses.pop(idx)
            print(f"Removed expense: {removed_expense}")
        else:
            print("Invalid expense number.")
    except ValueError:
        print("Please enter a valid number.")
while True:
    print("\nMenu:"
          "\n1. Add Expense"
          "\n2. View Expenses"
          "\n3. Delete Expense"
          "\n4. Exit")
    choice = input("Choose an option (1-4): ")
    if choice == '1':
        add_expense()
    elif choice == '2':
        view_expenses()
    elif choice == '3':
        delete_expense()
    elif choice == '4':
        print("Exiting the Expense Tracker App. Goodbye!")
        break
    else:
        print("Invalid choice. Please select a valid option.")
# Function to add an expense

