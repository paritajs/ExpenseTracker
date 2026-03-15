"""
Personal Expense Tracker
A simple application to track personal expenses
"""

import json
import os
from datetime import datetime
from collections import defaultdict


class ExpenseTracker:
    def __init__(self, filename="expenses.json"):
        self.filename = filename
        self.expenses = []
        self.load_data()
    
    def load_data(self):
        """Load expenses from JSON file"""
        if os.path.exists(self.filename):
            try:
                with open(self.filename, 'r') as f:
                    self.expenses = json.load(f)
                print(f"✓ Loaded {len(self.expenses)} expenses from {self.filename}")
            except json.JSONDecodeError:
                print("⚠ Error reading file. Starting with empty expense list.")
                self.expenses = []
        else:
            print("📝 Starting New Record!")
    
    def save_data(self):
        """Save expenses to JSON file"""
        with open(self.filename, 'w') as f:
            json.dump(self.expenses, f, indent=2)
        print(f"✓ Data saved to {self.filename}")
    
    def add_expense(self):
        """Add a new expense"""
        print("\n--- Add New Expense ---")
        
        # Get amount
        while True:
            try:
                amount = float(input("Enter amount ($): "))
                if amount <= 0:
                    print("Amount must be positive!")
                    continue
                break
            except ValueError:
                print("Please enter a valid number!")
        
        # Get category
        category = input("Enter category (e.g., Food, Transport, Entertainment): ").strip()
        if not category:
            category = "Other"
        
        # Get date
        while True:
            date_input = input("Enter date (YYYY-MM-DD) or press Enter for today: ").strip()
            if not date_input:
                date = datetime.now().strftime("%Y-%m-%d")
                break
            else:
                try:
                    # Validate date format
                    datetime.strptime(date_input, "%Y-%m-%d")
                    date = date_input
                    break
                except ValueError:
                    print("Invalid date format! Use YYYY-MM-DD")
        
        # Create expense entry
        expense = {
            "amount": amount,
            "category": category,
            "date": date
        }
        
        self.expenses.append(expense)
        self.save_data()
        print(f"✓ Added expense: ${amount:.2f} for {category} on {date}")
    
    def view_monthly_summary(self):
        """Display monthly spending summary"""
        print("\n--- Monthly Spending Summary ---")
        
        if not self.expenses:
            print("No expenses recorded yet!")
            return
        
        # Get month to view
        month_input = input("Enter month (YYYY-MM) or press Enter for current month: ").strip()
        if not month_input:
            month_input = datetime.now().strftime("%Y-%m")
        
        # Filter expenses for the specified month
        monthly_expenses = [
            exp for exp in self.expenses 
            if exp['date'].startswith(month_input)
        ]
        
        if not monthly_expenses:
            print(f"No expenses found for {month_input}")
            return
        
        # Calculate totals by category
        category_totals = defaultdict(float)
        total_spent = 0
        
        for expense in monthly_expenses:
            category_totals[expense['category']] += expense['amount']
            total_spent += expense['amount']
        
        # Display summary
        print(f"\n📊 Summary for {month_input}")
        print("-" * 40)
        
        for category, amount in sorted(category_totals.items()):
            percentage = (amount / total_spent) * 100
            print(f"{category:20s}: ${amount:8.2f} ({percentage:.1f}%)")
        
        print("-" * 40)
        print(f"{'TOTAL':20s}: ${total_spent:8.2f}")
        print(f"\nTotal expenses: {len(monthly_expenses)}")
    
    def view_all_expenses(self):
        """Display all expenses"""
        print("\n--- All Expenses ---")
        
        if not self.expenses:
            print("No expenses recorded yet!")
            return
        
        print(f"\nTotal: {len(self.expenses)} expenses")
        print("-" * 60)
        print(f"{'Date':<12} {'Category':<20} {'Amount':>10}")
        print("-" * 60)
        
        for expense in sorted(self.expenses, key=lambda x: x['date'], reverse=True):
            print(f"{expense['date']:<12} {expense['category']:<20} ${expense['amount']:>9.2f}")
        
        total = sum(exp['amount'] for exp in self.expenses)
        print("-" * 60)
        print(f"{'TOTAL':<32} ${total:>9.2f}")
    
    def run(self):
        """Main application loop"""
        print("\n" + "="*50)
        print("   💰 PERSONAL EXPENSE TRACKER 💰")
        print("="*50)
        
        while True:
            print("\n--- Main Menu ---")
            print("1. Add Expense")
            print("2. View Monthly Summary")
            print("3. View All Expenses")
            print("4. Exit")
            
            choice = input("\nEnter your choice (1-4): ").strip()
            
            if choice == '1':
                self.add_expense()
            elif choice == '2':
                self.view_monthly_summary()
            elif choice == '3':
                self.view_all_expenses()
            elif choice == '4':
                print("\n👋 Thanks for using Expense Tracker! Goodbye!")
                break
            else:
                print("❌ Invalid choice! Please enter 1-4.")


def main():
    tracker = ExpenseTracker()
    tracker.run()


if __name__ == "__main__":
    main()
