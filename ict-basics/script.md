# ICT Basics - Practice Scripts

## What This File Contains
Ready-to-use spreadsheet formulas and templates. Copy these into Excel or Google Sheets.

---

## Template 1: Sales Tracker Setup

### Step 1: Create This Structure

```
     A          B           C          D         E          F
1  Date     Customer    Product    Quantity   Price      Total
2
3
4
```

### Step 2: Add Sample Data

```
     A          B           C          D         E          F
1  Date     Customer    Product    Quantity   Price      Total
2  Jan 1    Ahmed       Laptop        2       50000    =D2*E2
3  Jan 2    Sara        Phone         5       15000    =D3*E3
4  Jan 3    Ali         Tablet        3       25000    =D4*E4
5  Jan 4    Fatima      Monitor       4       18000    =D5*E5
```

### Step 3: Add Summary Section (Row 8+)

```
     A              B
8   SUMMARY
9   ---------------------
10  Total Sales:   =SUM(F2:F100)
11  Total Units:   =SUM(D2:D100)
12  Orders:        =COUNTA(B2:B100)
13  Avg Order:     =AVERAGE(F2:F100)
14  Best Sale:     =MAX(F2:F100)
```

---

## Template 2: Monthly Budget Tracker

### Structure

```
     A              B           C           D
1   MONTHLY BUDGET - January 2024
2
3   INCOME
4   Category        Budget      Actual      Difference
5   Salary          80000       80000       =C5-B5
6   Freelance       10000       15000       =C6-B6
7   Other           5000        3000        =C7-B7
8   TOTAL INCOME    =SUM(B5:B7) =SUM(C5:C7) =C8-B8
9
10  EXPENSES
11  Category        Budget      Actual      Difference
12  Rent            25000       25000       =C12-B12
13  Utilities       5000        4500        =C13-B13
14  Food            15000       18000       =C14-B14
15  Transport       8000        7000        =C15-B15
16  Savings         20000       20000       =C16-B16
17  Other           10000       12000       =C17-B17
18  TOTAL EXPENSES  =SUM(B12:B17) =SUM(C12:C17) =C18-B18
19
20  NET BALANCE     =B8-B18     =C8-C18     =C20-B20
```

---

## Template 3: Inventory Manager

### Structure

```
     A          B         C        D          E           F
1   INVENTORY TRACKER
2
3   Product     Stock    Min      Status      Unit Cost   Total Value
4   Laptops     15       10       =IF(B4<C4,"REORDER","OK")  50000  =B4*E4
5   Phones      25       20       =IF(B5<C5,"REORDER","OK")  15000  =B5*E5
6   Tablets     8        15       =IF(B6<C6,"REORDER","OK")  25000  =B6*E6
7   Monitors    30       10       =IF(B7<C7,"REORDER","OK")  18000  =B7*E7
8
9   TOTAL INVENTORY VALUE: =SUM(F4:F7)
10  ITEMS TO REORDER: =COUNTIF(D4:D7,"REORDER")
```

**Business Analogy**: The IF formula is like a business rule - "IF stock is below minimum, show REORDER, otherwise show OK"

---

## Template 4: Invoice Calculator

### Structure

```
     A                B           C          D
1   INVOICE
2   Invoice #: 001
3   Date: =TODAY()
4
5   Customer: ABC Company
6
7   Item            Quantity    Price       Amount
8   Product A       5           1000        =B8*C8
9   Product B       3           2000        =B9*C9
10  Product C       2           1500        =B10*C10
11
12                              Subtotal:   =SUM(D8:D10)
13                              Tax (15%):  =D12*0.15
14                              TOTAL:      =D12+D13
```

---

## Formula Scripts - Copy & Use

### Script 1: Calculate Profit Margin

```
Cell A1: Revenue
Cell B1: 100000

Cell A2: Cost
Cell B2: 65000

Cell A3: Profit
Cell B3: =B1-B2

Cell A4: Margin %
Cell B4: =(B3/B1)*100
```

**Result**: Shows profit margin as percentage

---

### Script 2: Days Until Due Date

```
Cell A1: Due Date
Cell B1: 2024-02-15

Cell A2: Today
Cell B2: =TODAY()

Cell A3: Days Left
Cell B3: =B1-B2
```

**Result**: Shows days remaining until due date

---

### Script 3: Running Total

```
     A          B           C
1   Date       Amount      Running Total
2   Jan 1      5000        =B2
3   Jan 2      3000        =C2+B3
4   Jan 3      7000        =C3+B4
5   Jan 4      2000        =C4+B5
```

**Result**: Column C shows cumulative total

---

### Script 4: Conditional Status

```
Cell A1: Sales Amount
Cell B1: 50000

Cell A2: Status
Cell B2: =IF(B1>=100000,"Excellent",IF(B1>=50000,"Good",IF(B1>=25000,"Average","Needs Improvement")))
```

**Result**: Shows status based on amount

| Amount | Status |
|--------|--------|
| 100,000+ | Excellent |
| 50,000-99,999 | Good |
| 25,000-49,999 | Average |
| Below 25,000 | Needs Improvement |

---

### Script 5: Commission Calculator

```
     A              B           C
1   Salesperson    Sales       Commission
2   Ahmed          80000       =IF(B2>=100000,B2*0.10,IF(B2>=50000,B2*0.07,B2*0.05))
3   Sara           120000      =IF(B3>=100000,B3*0.10,IF(B3>=50000,B3*0.07,B3*0.05))
4   Ali            45000       =IF(B4>=100000,B4*0.10,IF(B4>=50000,B4*0.07,B4*0.05))
```

**Commission Rules**:
- 100,000+ → 10%
- 50,000-99,999 → 7%
- Below 50,000 → 5%

---

## Quick Formula Reference

### Essential Formulas

```
=SUM(A1:A10)           Add all numbers in range
=AVERAGE(A1:A10)       Find average
=MAX(A1:A10)           Find highest value
=MIN(A1:A10)           Find lowest value
=COUNT(A1:A10)         Count numbers
=COUNTA(A1:A10)        Count non-empty cells
```

### Math Operations

```
=A1+B1                 Add two cells
=A1-B1                 Subtract
=A1*B1                 Multiply
=A1/B1                 Divide
=A1*0.15               Calculate 15%
=(A1/B1)*100           Calculate percentage
```

### Conditional Formula

```
=IF(A1>100,"Yes","No")
"If A1 is greater than 100, show Yes, otherwise show No"
```

### Text Formulas

```
=CONCATENATE(A1," ",B1)    Join first name + space + last name
=UPPER(A1)                 Convert to UPPERCASE
=LOWER(A1)                 Convert to lowercase
=LEN(A1)                   Count characters
```

---

## Practice Exercises

1. **Build a sales tracker** with at least 10 entries
2. **Calculate monthly totals** using SUM
3. **Add status column** using IF formula
4. **Create a budget** with income and expenses
5. **Build an invoice** that calculates tax automatically
