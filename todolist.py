# # step 1: imports + username + filename
# import os, json

# username = input("Enter your username: ").strip()
# while not username:
#     username = input("Username can't be empty. Enter your username: ").strip()

# filename = f"{username}_todos.json"
# print(f"Welcome, {username}! Using file:l {filename}")

# # step 2: load or initialize tasks
# def load_tasks(path):
#     if os.path.exists(path):
#         try:
#             with open(path, "r", encoding="utf-8") as f:
#                 data = json.load(f)
#             # basic shape check
#             if not isinstance(data, dict):
#                 raise ValueError
#             data.setdefault("pending", [])
#             data.setdefault("completed", [])
#             return {"pending": list(data["pending"]), "completed": list(data["completed"])}
#         except Exception:
#             print("Your file was corrupt or unreadable. Starting fresh.")
#     return {"pending": [], "completed": []}

# def save_tasks(path, tasks):
#     with open(path, "w", encoding="utf-8") as f:
#         json.dump(tasks, f, indent=2, ensure_ascii=False)

# tasks = load_tasks(filename)
# print("Tasks loaded.")

# # step 3: pretty printing of tasks
# def print_tasks(tasks):
#     print("\n--- Pending Tasks ---")
#     if tasks["pending"]:
#         for i, t in enumerate(tasks["pending"], 1):
#             print(f"{i}. {t}")
#     else:
#         print("(none)")

#     print("\n--- Completed Tasks ---")
#     if tasks["completed"]:
#         for i, t in enumerate(tasks["completed"], 1):
#             print(f"{i}. {t}")
#     else:
#         print("(none)")

# # step 4: add a task
# def add_task(tasks):
#     desc = input("Enter new task: ").strip()
#     if not desc:
#         print("No task entered.")
#         return
#     tasks["pending"].append(desc)
#     print(f"Added: {desc}")

# # step 5: complete a task by number
# def complete_task(tasks):
#     if not tasks["pending"]:
#         print("No pending tasks to complete.")
#         return
#     print_tasks(tasks)
#     choice = input("Enter the number of the task to mark as complete: ").strip()
#     if not choice.isdigit():
#         print("Please enter a valid number.")
#         return
#     idx = int(choice) - 1
#     if idx < 0 or idx >= len(tasks["pending"]):
#         print("Number out of range.")
#         return
#     task = tasks["pending"].pop(idx)
#     tasks["completed"].append(task)
#     print(f"Marked complete: {task}")

# # step 6: delete from pending or completed
# def delete_task(tasks):
#     print_tasks(tasks)
#     where = input("Delete from (pending/completed)? ").strip().lower()
#     if where not in ("pending", "completed"):
#         print("Please type 'pending' or 'completed'.")
#         return
#     the_list = tasks[where]
#     if not the_list:
#         print(f"No tasks in {where} to delete.")
#         return
#     choice = input(f"Enter the number in {where} to delete: ").strip()
#     if not choice.isdigit():
#         print("Please enter a valid number.")
#         return
#     idx = int(choice) - 1
#     if idx < 0 or idx >= len(the_list):
#         print("Number out of range.")
#         return
#     removed = the_list.pop(idx)
#     print(f"Deleted from {where}: {removed}")

# # step 7: menu loop
# def menu():
#     while True:
#         print("\nWhat would you like to do?")
#         print(" - add")
#         print(" - view")
#         print(" - complete")
#         print(" - delete")
#         print(" - quit")
#         cmd = input("> ").strip().lower()

#         if cmd == "add":
#             add_task(tasks)
#             save_tasks(filename, tasks)
#         elif cmd == "view":
#             print_tasks(tasks)
#         elif cmd == "complete":
#             complete_task(tasks)
#             save_tasks(filename, tasks)
#         elif cmd == "delete":
#             delete_task(tasks)
#             save_tasks(filename, tasks)
#         elif cmd == "quit":
#             save_tasks(filename, tasks)
#             print("Goodbye!")
#             break
#         else:
#             print("Unknown option. Try: add/view/complete/delete/quit")     

# menu()

import datetime
import json
import os

# Data structure to store expenses
expenses = []
# Dictionary to store monthly budgets
budgets = {}

def save_data():
    """Saves the expenses and budgets to a JSON file."""
    with open('expenses.json', 'w') as f:
        json.dump({'expenses': expenses, 'budgets': budgets}, f, indent=4)

def load_data():
    """Loads expenses and budgets from a JSON file."""
    global expenses, budgets
    if os.path.exists('expenses.json'):
        with open('expenses.json', 'r') as f:
            data = json.load(f)
            expenses = data.get('expenses', [])
            budgets = data.get('budgets', {})
    else:
        print("No previous data found. Starting with an empty tracker.")


def add_expense():
    """Adds a new expense with description, amount, date, and category."""
    while True:
        try:
            description = input("Enter expense description: ")
            amount = float(input("Enter amount: "))
            category = input("Enter category (e.g., 'food', 'transport'): ").lower()
            date = datetime.date.today().isoformat()
            
            # Check for a budget and warn if exceeded
            month_key = datetime.date.today().strftime('%Y-%m')
            if month_key in budgets:
                monthly_total = sum(e['amount'] for e in expenses if e['date'].startswith(month_key))
                if (monthly_total + amount) > budgets[month_key]:
                    print(f"\nWarning: Adding this expense will exceed your budget of ${budgets[month_key]:.2f} for this month!")

            # Determine the new expense ID
            new_id = 1
            if expenses:
                new_id = max(e['id'] for e in expenses) + 1

            expenses.append({
                'id': new_id,
                'description': description,
                'amount': amount,
                'date': date,
                'category': category
            })
            print("\nExpense added successfully.")
            save_data()
            break
        except ValueError:
            print("Invalid amount. Please enter a number.")
            
def update_expense():
    """Updates an existing expense."""
    if not expenses:
        print("No expenses to update.")
        return
        
    try:
        view_expenses()
        expense_id = int(input("\nEnter the ID of the expense to update: "))
        expense_to_update = next((e for e in expenses if e['id'] == expense_id), None)
        
        if expense_to_update:
            new_description = input(f"Enter new description (current: {expense_to_update['description']}): ")
            new_amount = input(f"Enter new amount (current: {expense_to_update['amount']}): ")
            new_category = input(f"Enter new category (current: {expense_to_update['category']}): ")

            if new_description:
                expense_to_update['description'] = new_description
            if new_amount:
                expense_to_update['amount'] = float(new_amount)
            if new_category:
                expense_to_update['category'] = new_category.lower()

            print("\nExpense updated successfully.")
            save_data()
        else:
            print("Expense not found.")
    except (ValueError, StopIteration):
        print("Invalid ID. Please enter a number from the list.")

def delete_expense():
    """Deletes an expense by its ID."""
    if not expenses:
        print("No expenses to delete.")
        return
    
    try:
        view_expenses()
        expense_id = int(input("\nEnter the ID of the expense to delete: "))
        # global expenses
        initial_count = len(expenses)
        expenses = [e for e in expenses if e['id'] != expense_id]
        if len(expenses) < initial_count:
            print("\nExpense deleted successfully.")
            save_data()
        else:
            print("Expense not found.")
    except ValueError:
        print("Invalid ID. Please enter a number.")

def view_expenses():
    """Views all expenses with their details."""
    if not expenses:
        print("No expenses recorded yet.")
        return
        
    print("\n--- All Expenses ---")
    for expense in expenses:
        print(f"ID: {expense['id']} | Date: {expense['date']} | Category: {expense['category'].capitalize()} | Description: {expense['description']} | Amount: ${expense['amount']:.2f}")
    print("--------------------")

def view_summary():
    """Provides a summary of all expenses."""
    total_expenses = sum(e['amount'] for e in expenses)
    print("\n--- Expense Summary ---")
    print(f"Total Expenses: ${total_expenses:.2f}")
    print("-----------------------")

def view_monthly_summary():
    """Views a summary of expenses for a specific month of the current year."""
    try:
        month = int(input("Enter month (1-12) for summary: "))
        if not 1 <= month <= 12:
            print("Invalid month. Please enter a number between 1 and 12.")
            return

        current_year = datetime.date.today().year
        monthly_expenses = [
            e for e in expenses 
            if datetime.datetime.strptime(e['date'], '%Y-%m-%d').month == month
        ]
        
        if not monthly_expenses:
            print(f"No expenses found for month {month}.")
            return

        total_monthly_expenses = sum(e['amount'] for e in monthly_expenses)
        print(f"\n--- Summary for Month {month} ---")
        print(f"Total for the month: ${total_monthly_expenses:.2f}")
        print("-----------------------------------")
        
    except ValueError:
        print("Invalid input. Please enter a number.")

def set_budget():
    """Sets a monthly budget."""
    try:
        month_key = datetime.date.today().strftime('%Y-%m')
        budget_amount = float(input("Enter budget for the current month: $"))
        budgets[month_key] = budget_amount
        print("\nBudget set successfully.")
        save_data()
    except ValueError:
        print("Invalid amount. Please enter a number.")

def export_to_json():
    """Exports all expenses to a JSON file."""
    if not expenses:
        print("No expenses to export.")
        return

    file_name = "exported_expenses.json"
    with open(file_name, 'w') as json_file:
        json.dump(expenses, json_file, indent=4)

    print(f"\nExpenses exported to '{file_name}' successfully.")

def main():
    """Main function to run the command-line application."""
    load_data()
    print("Welcome to your Expense Tracker!")
    while True:
        print("\n--- Menu ---")
        print("1. Add an expense")
        print("2. Update an expense")
        print("3. Delete an expense")
        print("4. View all expenses")
        print("5. View total summary")
        print("6. View monthly summary")
        print("7. Set monthly budget")
        print("8. Export to JSON")
        print("9. Exit")
        
        choice = input("Enter your choice (1-9): ")
        
        if choice == '1':
            add_expense()
        elif choice == '2':
            update_expense()
        elif choice == '3':
            delete_expense()
        elif choice == '4':
            view_expenses()
        elif choice == '5':
            view_summary()
        elif choice == '6':
            view_monthly_summary()
        elif choice == '7':
            set_budget()
        elif choice == '8':
            export_to_json()
        elif choice == '9':
            print("Exiting application. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 9.")

if __name__ == "__main__":
    main()
