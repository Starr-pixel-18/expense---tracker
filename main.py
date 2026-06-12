print("Hello, Expense Tracker!")

import json
from datetime import datetime

# File to store expenses
DATA_FILE = "expenses.json"

def load_expenses():
    try:
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []

def save_expenses(expenses):
    with open(DATA_FILE, "w") as f:
        json.dump(expenses, f, indent=4)

def add_expense(expenses):
    amount = float(input("Enter amount: ₹"))
    category = input("Enter category (Food, Transport, Rent, Shopping, etc.): ")
    description = input("Enter description: ")
    
    expense = {
        "date": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "amount": amount,
        "category": category,
        "description": description
    }
    
    expenses.append(expense)
    save_expenses(expenses)
    print("✅ Expense added successfully!\n")

def view_expenses(expenses):
    if not expenses:
        print("No expenses yet.\n")
        return
    
    print("\n" + "="*60)
    print(f"{'Date':<20} {'Category':<15} {'Amount':<10} Description")
    print("="*60)
    
    total = 0
    for exp in expenses:
        print(f"{exp['date']:<20} {exp['category']:<15} ₹{exp['amount']:<10} {exp['description']}")
        total += exp['amount']
    
    print("="*60)
    print(f"Total Spent: ₹{total:.2f}\n")

def main():
    expenses = load_expenses()
    
    while True:
        print("=== Expense Tracker ===")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Exit")
        
        choice = input("Choose an option (1-3): ")
        
        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            print("👋 Goodbye!")
            break
        else:
            print("Invalid option. Try again.\n")

if __name__ == "__main__":
    print("Hello, Expense Tracker! 💰\n")
    main()
