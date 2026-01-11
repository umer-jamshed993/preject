# ============================================
#       BUSINESS EXPENSE TRACKER
#       Built with Python
# ============================================

# ------ FUNCTIONS (Your "Departments") ------

def show_expenses(names, amounts):
    """Display all expenses in a nice format"""
    print("\n--- Your Expenses ---")
    for i in range(len(names)):
        print(f"{names[i]}: ${amounts[i]}")


def show_summary(amounts):
    """Calculate and display expense summary"""
    print("\n--- Summary ---")
    print(f"Total Expenses: ${sum(amounts)}")
    print(f"Average Expense: ${sum(amounts) / len(amounts):.2f}")
    print(f"Highest Expense: ${max(amounts)}")
    print(f"Lowest Expense: ${min(amounts)}")
    print(f"Number of Expenses: {len(amounts)}")


def add_expense(names, amounts, new_name, new_amount):
    """Add a new expense to our lists"""
    names.append(new_name)
    amounts.append(new_amount)
    print(f"\n✓ Added: {new_name} - ${new_amount}")


# ------ MAIN PROGRAM ------

print("=" * 40)
print("    BUSINESS EXPENSE TRACKER")
print("=" * 40)

# Step 1: Create your expense lists (like spreadsheet columns)
expense_names = [
    "Office Rent",
    "Utilities",
    "Office Supplies",
    "Marketing"
]

expense_amounts = [
    15000,
    3000,
    2500,
    8000
]

# Step 2: Show current expenses
show_expenses(expense_names, expense_amounts)

# Step 3: Add a new expense
add_expense(expense_names, expense_amounts, "Travel", 5000)
add_expense(expense_names, expense_amounts, "Software", 1500)

# Step 4: Show updated list and summary
show_expenses(expense_names, expense_amounts)
show_summary(expense_amounts)

print("\n" + "=" * 40)
print("    END OF REPORT")
print("=" * 40)


# ============================================
#   TRY THESE EXERCISES:
#
#   1. Add your own expense using add_expense()
#   2. Change the starting expense amounts
#   3. Add more expense categories
#   4. Calculate profit: revenue - total_expenses
# ============================================
