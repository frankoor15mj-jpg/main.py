# Small Business Accounting App - Kenya
# Income, Expenses, Balance, Monthly Report, View All, Delete, Payment Method

import json
import os
from datetime import datetime

FILE = "transactions.json"

def load_data():
    if os.path.exists(FILE):
        with open(FILE, "r") as f:
            return json.load(f)
    return []

def save_data(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=2)

def add_transaction():
    print("\n1. Income  |  2. Expense")
    choice = input("Choose (1/2): ")
    type_name = "Income" if choice == "1" else "Expense"
    category = input("Category (Sales, Rent, Transport, Stock, Offering): ")
    amount = float(input("Amount (KES): "))
    print("Payment: 1. M-Pesa | 2. Cash | 3. Bank")
    pay = input("Choose (1/2/3): ")
    payment = {"1":"M-Pesa","2":"Cash","3":"Bank"}.get(pay, "Cash")
    note = input("Note: ")
    date = datetime.now().strftime("%Y-%m-%d")
    data = load_data()
    data.append({"date":date,"type":type_name,"category":category,"amount":amount,"payment":payment,"note":note})
    save_data(data)
    print("Saved!")

def view_all():
    data = load_data()
    if not data:
        print("\nNo transactions yet.")
        return
    print("\n--- ALL TRANSACTIONS ---")
    for i, t in enumerate(data, 1):
        print(f"{i}. {t['date']} | {t['type']} | {t['category']} | KES {t['amount']} | {t.get('payment','Cash')} | {t['note']}")

def delete_transaction():
    view_all()
    data = load_data()
    if not data:
        return
    try:
        num = int(input("\nEnter number to delete: "))
        removed = data.pop(num-1)
        save_data(data)
        print(f"Deleted: {removed['category']} KES {removed['amount']}")
    except:
        print("Invalid number")

def show_balance():
    data = load_data()
    income = sum(t["amount"] for t in data if t["type"] == "Income")
    expense = sum(t["amount"] for t in data if t["type"] == "Expense")
    print(f"\nTotal Income: KES {income}")
    print(f"Total Expenses: KES {expense}")
    print(f"Balance: KES {income - expense}")

def monthly_report():
    data = load_data()
    month = input("Enter month (YYYY-MM e.g 2026-12): ")
    income = sum(t["amount"] for t in data if t["type"] == "Income" and t["date"].startswith(month))
    expense = sum(t["amount"] for t in data if t["type"] == "Expense" and t["date"].startswith(month))
    print(f"\n--- Report for {month} ---")
    print(f"Income: KES {income}")
    print(f"Expenses: KES {expense}")
    print(f"Balance: KES {income - expense}")

def main():
    while True:
        print("\n=== SMALL BUSINESS ACCOUNTING ===")
        print("1. Add Income / Expense")
        print("2. View All Transactions")
        print("3. Delete Transaction")
        print("4. Show Balance")
        print("5. Monthly Report")
        print("6. Exit")
        choice = input("Choose: ")
        if choice == "1":
            add_transaction()
        elif choice == "2":
            view_all()
        elif choice == "3":
            delete_transaction()
        elif choice == "4":
            show_balance()
        elif choice == "5":
            monthly_report()
        elif choice == "6":
            print("Bye!")
            break
        else:
            print("Invalid choice, try again")

if __name__ == "__main__":
    main()
