# Calculus Practice Problems for Business Students

## Level 1: Power Rule Basics

### Problem 1.1
Find the derivative of:
```
f(x) = x^4
```

**Solution:**
```
f'(x) = 4x^3

Steps:
1. Power is 4
2. Bring down the 4: 4 × x
3. Reduce power by 1: 4-1 = 3
4. Answer: 4x^3
```

---

### Problem 1.2
Find the derivative of:
```
f(x) = 3x^5
```

**Solution:**
```
f'(x) = 15x^4

Steps:
1. Constant = 3, Power = 5
2. Multiply constant × power: 3 × 5 = 15
3. Reduce power: 5-1 = 4
4. Answer: 15x^4
```

---

### Problem 1.3
Find the derivative of:
```
f(x) = 2x^3 + 5x^2 - 3x + 10
```

**Solution:**
```
f'(x) = 6x^2 + 10x - 3

Steps:
1. 2x^3 → 2×3×x^2 = 6x^2
2. 5x^2 → 5×2×x^1 = 10x
3. 3x → 3×1×x^0 = 3
4. 10 → 0 (constants disappear)
5. Answer: 6x^2 + 10x - 3
```

---

## Level 2: Marginal Cost & Revenue

### Problem 2.1 - Marginal Cost
A company's total cost function is:
```
C(x) = 500 + 25x + 0.05x^2
```
Where x = units produced.

**Questions:**
1. Find the marginal cost function C'(x)
2. Calculate the marginal cost when producing 200 units

**Solution:**
```
1. Marginal Cost Function:
   C'(x) = 0 + 25 + 0.1x
   C'(x) = 25 + 0.1x

2. At x = 200:
   C'(200) = 25 + 0.1(200)
   C'(200) = 25 + 20
   C'(200) = Rs. 45

Meaning: The 201st unit costs Rs. 45 to produce
```

---

### Problem 2.2 - Marginal Revenue
A company's revenue function is:
```
R(x) = 100x - 0.02x^2
```

**Questions:**
1. Find the marginal revenue function R'(x)
2. Calculate marginal revenue when selling 500 units

**Solution:**
```
1. Marginal Revenue Function:
   R'(x) = 100 - 0.04x

2. At x = 500:
   R'(500) = 100 - 0.04(500)
   R'(500) = 100 - 20
   R'(500) = Rs. 80

Meaning: Selling the 501st unit adds Rs. 80 to revenue
```

---

### Problem 2.3 - Marginal Profit
Given:
```
Revenue: R(x) = 80x - 0.01x^2
Cost: C(x) = 200 + 30x + 0.02x^2
```

**Questions:**
1. Find the profit function P(x)
2. Find the marginal profit function P'(x)
3. Calculate marginal profit at x = 100

**Solution:**
```
1. Profit = Revenue - Cost
   P(x) = (80x - 0.01x^2) - (200 + 30x + 0.02x^2)
   P(x) = 80x - 0.01x^2 - 200 - 30x - 0.02x^2
   P(x) = -0.03x^2 + 50x - 200

2. Marginal Profit:
   P'(x) = -0.06x + 50

3. At x = 100:
   P'(100) = -0.06(100) + 50
   P'(100) = -6 + 50
   P'(100) = Rs. 44

Meaning: The 101st unit adds Rs. 44 to profit
```

---

## Level 3: Profit Maximization

### Problem 3.1 - Maximum Profit
A company's profit function is:
```
P(x) = -2x^2 + 120x - 800
```

**Questions:**
1. Find the quantity that maximizes profit
2. Calculate the maximum profit

**Solution:**
```
Step 1: Find derivative
P'(x) = -4x + 120

Step 2: Set derivative = 0
-4x + 120 = 0
-4x = -120
x = 30 units

Step 3: Calculate maximum profit
P(30) = -2(30)^2 + 120(30) - 800
P(30) = -2(900) + 3600 - 800
P(30) = -1800 + 3600 - 800
P(30) = Rs. 1000

Answer:
- Produce 30 units for maximum profit
- Maximum profit = Rs. 1000
```

---

### Problem 3.2 - Price Optimization
A shop sells shirts. The demand function is:
```
Price: p = 500 - 2x (price per shirt in Rs.)
Where x = number of shirts sold
```

**Questions:**
1. Find the revenue function R(x)
2. Find the quantity that maximizes revenue
3. What price should they charge?

**Solution:**
```
Step 1: Revenue = Price × Quantity
R(x) = p × x
R(x) = (500 - 2x) × x
R(x) = 500x - 2x^2

Step 2: Find derivative
R'(x) = 500 - 4x

Step 3: Set derivative = 0
500 - 4x = 0
-4x = -500
x = 125 shirts

Step 4: Find optimal price
p = 500 - 2(125)
p = 500 - 250
p = Rs. 250

Answer:
- Sell 125 shirts
- Price each shirt at Rs. 250
- Maximum revenue = 125 × 250 = Rs. 31,250
```

---

### Problem 3.3 - Cost Minimization
A factory's average cost function is:
```
AC(x) = x^2 - 40x + 500
```

**Questions:**
1. Find the quantity that minimizes average cost
2. What is the minimum average cost?

**Solution:**
```
Step 1: Find derivative
AC'(x) = 2x - 40

Step 2: Set derivative = 0
2x - 40 = 0
2x = 40
x = 20 units

Step 3: Calculate minimum average cost
AC(20) = (20)^2 - 40(20) + 500
AC(20) = 400 - 800 + 500
AC(20) = Rs. 100

Answer:
- Produce 20 units for lowest average cost
- Minimum average cost = Rs. 100 per unit
```

---

## Quick Practice (Try These Yourself!)

### Derivatives Only
1. f(x) = x^6 → f'(x) = ?
2. f(x) = 4x^3 → f'(x) = ?
3. f(x) = x^2 + 3x - 7 → f'(x) = ?

**Answers:** 1) 6x^5, 2) 12x^2, 3) 2x + 3

---

### Business Applications
4. Cost function: C(x) = 100 + 20x + 0.5x^2
   Find marginal cost at x = 10
   **Answer:** C'(10) = 30

5. Profit: P(x) = -x^2 + 50x - 100
   Find quantity for maximum profit
   **Answer:** x = 25 units

6. Revenue: R(x) = 200x - 0.5x^2
   Find maximum revenue
   **Answer:** At x = 200, R = Rs. 20,000

---

## Formula Quick Reference

```
POWER RULE:
xⁿ → n·x^(n-1)

CONSTANTS:
c → 0 (disappears)
cx → c
cx^n → c·n·x^(n-1)

FINDING MAX/MIN:
1. Take derivative f'(x)
2. Set f'(x) = 0
3. Solve for x
4. Plug back into original f(x)

BUSINESS TERMS:
Marginal Cost = C'(x) = cost of one more unit
Marginal Revenue = R'(x) = revenue from one more unit
Marginal Profit = P'(x) = profit from one more unit
Maximum Profit → where P'(x) = 0
```
