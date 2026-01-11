# Python Basics - Practice Scripts

## What This File Contains
Ready-to-use Python code examples for practice. Copy, run, and modify these to build your skills.

---

## Script 1: Simple Calculator

```python
# ====== BUSINESS CALCULATOR ======
# A simple calculator for business math

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Cannot divide by zero!"
    return a / b

# ====== TRY IT ======
revenue = 50000
expenses = 35000

profit = subtract(revenue, expenses)
print("Profit:", profit)

tax_rate = 0.20
tax = multiply(profit, tax_rate)
print("Tax:", tax)

net_profit = subtract(profit, tax)
print("Net Profit:", net_profit)
```

**Expected Output:**
```
Profit: 15000
Tax: 3000.0
Net Profit: 12000.0
```

---

## Script 2: Customer List Manager

```python
# ====== CUSTOMER LIST MANAGER ======
# Manage a list of customers

# Create customer list
customers = ["Ahmed", "Sara", "Ali", "Fatima"]

# Show all customers
print("=== All Customers ===")
for i, customer in enumerate(customers, 1):
    print(f"{i}. {customer}")

# Add new customer
new_customer = "Omar"
customers.append(new_customer)
print(f"\nAdded: {new_customer}")

# Count customers
print(f"Total customers: {len(customers)}")

# Find a customer
search_name = "Sara"
if search_name in customers:
    print(f"{search_name} is in our list!")
else:
    print(f"{search_name} not found.")
```

---

## Script 3: Sales Report Generator

```python
# ====== SALES REPORT GENERATOR ======
# Generate a simple sales report

# Sales data
products = ["Laptop", "Phone", "Tablet", "Monitor"]
quantities = [5, 12, 8, 3]
prices = [45000, 15000, 25000, 18000]

# Calculate totals
def generate_report(products, quantities, prices):
    print("=" * 50)
    print("SALES REPORT")
    print("=" * 50)

    grand_total = 0

    for i in range(len(products)):
        line_total = quantities[i] * prices[i]
        grand_total += line_total
        print(f"{products[i]}: {quantities[i]} units x ${prices[i]:,} = ${line_total:,}")

    print("-" * 50)
    print(f"GRAND TOTAL: ${grand_total:,}")
    print(f"Total Units Sold: {sum(quantities)}")
    print(f"Average Sale Value: ${grand_total // len(products):,}")
    print("=" * 50)

# Run the report
generate_report(products, quantities, prices)
```

**Expected Output:**
```
==================================================
SALES REPORT
==================================================
Laptop: 5 units x $45,000 = $225,000
Phone: 12 units x $15,000 = $180,000
Tablet: 8 units x $25,000 = $200,000
Monitor: 3 units x $18,000 = $54,000
--------------------------------------------------
GRAND TOTAL: $659,000
Total Units Sold: 28
Average Sale Value: $164,750
==================================================
```

---

## Script 4: Budget Tracker

```python
# ====== MONTHLY BUDGET TRACKER ======
# Track income and expenses

# Budget categories
categories = ["Salary", "Rent", "Utilities", "Food", "Transport", "Savings"]
amounts = [80000, -25000, -5000, -15000, -8000, -10000]
# Positive = income, Negative = expense

def budget_summary(categories, amounts):
    print("\n=== MONTHLY BUDGET ===\n")

    income = 0
    expenses = 0

    for i in range(len(categories)):
        amount = amounts[i]
        if amount > 0:
            income += amount
            print(f"+ {categories[i]}: ${amount:,}")
        else:
            expenses += abs(amount)
            print(f"- {categories[i]}: ${abs(amount):,}")

    balance = income - expenses

    print("\n" + "-" * 30)
    print(f"Total Income:   ${income:,}")
    print(f"Total Expenses: ${expenses:,}")
    print(f"Balance:        ${balance:,}")

    if balance > 0:
        print("\nStatus: You're saving money!")
    elif balance < 0:
        print("\nStatus: Warning - spending more than earning!")
    else:
        print("\nStatus: Breaking even")

budget_summary(categories, amounts)
```

---

## Script 5: Percentage Calculator

```python
# ====== PERCENTAGE CALCULATOR ======
# Common business percentage calculations

def calculate_percentage(part, whole):
    """Find what percentage 'part' is of 'whole'"""
    return (part / whole) * 100

def find_percentage_of(percentage, number):
    """Find X% of a number"""
    return (percentage / 100) * number

def percentage_change(old_value, new_value):
    """Calculate percentage increase or decrease"""
    change = ((new_value - old_value) / old_value) * 100
    return change

# ====== BUSINESS EXAMPLES ======

# Example 1: What percentage is 25 of 200?
result = calculate_percentage(25, 200)
print(f"25 is {result}% of 200")

# Example 2: Find 15% of 50,000 (tax calculation)
tax = find_percentage_of(15, 50000)
print(f"15% of 50,000 = {tax}")

# Example 3: Sales grew from 100,000 to 125,000
growth = percentage_change(100000, 125000)
print(f"Sales growth: {growth}%")

# Example 4: Profit margin
revenue = 200000
profit = 40000
margin = calculate_percentage(profit, revenue)
print(f"Profit margin: {margin}%")
```

---

## Quick Reference - Copy These Patterns

```python
# === VARIABLES ===
name = "text"           # String (text)
amount = 100            # Integer (whole number)
rate = 0.15             # Float (decimal)
is_active = True        # Boolean (yes/no)

# === LISTS ===
items = [1, 2, 3, 4, 5]
items.append(6)         # Add to end
first = items[0]        # Get first item
last = items[-1]        # Get last item
count = len(items)      # Count items

# === CALCULATIONS ===
total = sum(items)
average = sum(items) / len(items)
highest = max(items)
lowest = min(items)

# === LOOPS ===
for item in items:
    print(item)

for i in range(5):      # 0, 1, 2, 3, 4
    print(i)

# === FUNCTIONS ===
def my_function(input_value):
    result = input_value * 2
    return result

# === CONDITIONALS ===
if amount > 100:
    print("Large order")
elif amount > 50:
    print("Medium order")
else:
    print("Small order")
```

---

## Practice Exercises

Try modifying the scripts above:

1. **Calculator**: Add a function for calculating percentage
2. **Customer List**: Add a function to remove a customer
3. **Sales Report**: Add a "Best Seller" calculation
4. **Budget Tracker**: Add more categories
5. **Percentage Calculator**: Calculate discount prices
