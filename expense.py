import os 
import json
import datetime

def save_data():
    with open('expenses.json', 'w') as f:
        json.dump({'expenses': expenses, 'budgets': budgets}, f, indent=4)      

def view_expense():
    global expenses, budgets
    if os.path.exists('expenses.json'):
        with open('expenses.json', 'r') as f:
            data = json.load(f)
            expenses = data.get('expenses', [])
            budgets = data.get('budgets', {})
    else:
        print("No previous data found. Starting with an empty tracker.")

def add_expense():
    view_expense()    
    while True:
        try:
            description = input("Enter expense description: ")
            amount = float(input("Enter amount: "))
            category = input("Enter category (e.g., 'food', 'transport'): ").lower()
            date = datetime.date.today().isoformat()
            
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
            
def view_expenses():
    if not expenses:
        print("No expenses recorded yet.")
        return
        
    print("\n--- All Expenses ---")
    for expense in expenses:
        print(f"ID: {expense['id']} | Date: {expense['date']} | Category: {expense['category'].capitalize()} | Description: {expense['description']} | Amount: ${expense['amount']:.2f}")
    print("--------------------")

def expense_menu():
    expense = True
    while expense:
        print("1. Add expenses")
        print("2. Update expenses")
        print("3. delete expenses")
        print("4. view expenses")
        print("5. view all expense")
        print("6. view all expense for a specific month")
        print("7. exist")

        choice = input("Enter your choice:  ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            pass
        elif choice == "3":
            pass
        elif choice == "4":
            view_expense()
        elif choice == "5":
            pass
        elif choice == "6":
            pass
        elif choice == "7":
            expense = False
        else:
            raise ValueError("Select only from the above options")
        

def main():
    ex = input("Enter expense name: ").strip()
    ex_path = os.path.join('Expenses_manager', f"{ex}.json")
    if os.path.exists(ex_path):
        print("Welcome")
    else:
        print("Welcomne to our expense app")    
    return
expense_menu()
main()
