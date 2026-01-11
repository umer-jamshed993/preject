# Calculus Basics - Practice Scripts

## What This File Contains
Step-by-step solved problems and formula templates for practicing business calculus.

---

## Formula 1: Power Rule Practice

### The Rule
```
If f(x) = xⁿ
Then f'(x) = n × x^(n-1)

"Bring the power down, reduce power by 1"
```

### Practice Problems (Solved)

| Function f(x) | Step 1: Bring down | Step 2: Reduce power | Answer f'(x) |
|---------------|-------------------|---------------------|--------------|
| x² | 2 × x | 2-1 = 1 | **2x** |
| x³ | 3 × x | 3-1 = 2 | **3x²** |
| x⁴ | 4 × x | 4-1 = 3 | **4x³** |
| x⁵ | 5 × x | 5-1 = 4 | **5x⁴** |
| x¹ | 1 × x | 1-1 = 0 | **1** |

### With Constants

| Function f(x) | Calculation | Answer f'(x) |
|---------------|-------------|--------------|
| 5x² | 5 × 2 × x¹ | **10x** |
| 3x⁴ | 3 × 4 × x³ | **12x³** |
| 7x³ | 7 × 3 × x² | **21x²** |
| 2x⁵ | 2 × 5 × x⁴ | **10x⁴** |

---

## Formula 2: Sum and Difference Rule

### The Rule
```
If f(x) = g(x) + h(x)
Then f'(x) = g'(x) + h'(x)

"Take derivative of each part separately"
```

### Practice Problems (Solved)

**Problem 1**: f(x) = x³ + 2x² - 5x + 10

```
Step 1: Break into parts
  x³  →  3x²
  2x² →  4x
  -5x →  -5
  10  →  0 (constants disappear)

Answer: f'(x) = 3x² + 4x - 5
```

**Problem 2**: f(x) = 4x⁴ - 3x³ + 2x² - x + 7

```
Step 1: Take derivative of each term
  4x⁴ →  16x³
  -3x³ → -9x²
  2x²  → 4x
  -x   → -1
  7    → 0

Answer: f'(x) = 16x³ - 9x² + 4x - 1
```

---

## Formula 3: Marginal Cost Calculation

### The Setup
```
Cost Function: C(x) = Fixed Costs + Variable Costs + Growth Costs
Example: C(x) = 1000 + 50x + 0.1x²

Where:
- 1000 = fixed costs (rent, equipment)
- 50x = variable costs ($50 per unit)
- 0.1x² = increasing costs at higher production
```

### Solved Example

**Problem**: Find marginal cost when producing 100 units

**Cost Function**: C(x) = 1000 + 50x + 0.1x²

```
Step 1: Find derivative (marginal cost function)
  1000 → 0
  50x  → 50
  0.1x² → 0.2x

Marginal Cost: C'(x) = 50 + 0.2x

Step 2: Plug in x = 100
  C'(100) = 50 + 0.2(100)
  C'(100) = 50 + 20
  C'(100) = $70

Answer: The 101st unit costs $70 to produce
```

---

## Formula 4: Profit Maximization

### The Golden Rule
```
Maximum profit occurs when:
1. P'(x) = 0  (derivative equals zero)
2. Solve for x (find the quantity)
3. Plug x back into P(x) for maximum profit
```

### Solved Example 1

**Problem**: Maximize profit for P(x) = -2x² + 100x - 200

```
Step 1: Find derivative
  -2x² → -4x
  100x → 100
  -200 → 0

P'(x) = -4x + 100

Step 2: Set derivative = 0
  -4x + 100 = 0
  -4x = -100
  x = 25 units

Step 3: Find maximum profit
  P(25) = -2(25)² + 100(25) - 200
  P(25) = -2(625) + 2500 - 200
  P(25) = -1250 + 2500 - 200
  P(25) = $1,050

Answer: Sell 25 units for maximum profit of $1,050
```

### Solved Example 2

**Problem**: Maximize profit for P(x) = -x² + 80x - 500

```
Step 1: Find derivative
  -x² → -2x
  80x → 80
  -500 → 0

P'(x) = -2x + 80

Step 2: Set derivative = 0
  -2x + 80 = 0
  -2x = -80
  x = 40 units

Step 3: Find maximum profit
  P(40) = -(40)² + 80(40) - 500
  P(40) = -1600 + 3200 - 500
  P(40) = $1,100

Answer: Sell 40 units for maximum profit of $1,100
```

---

## Formula 5: Revenue Optimization

### The Setup
```
Revenue = Price × Quantity
R(x) = p × x

But price often depends on quantity (demand curve):
p = 100 - 2x (price decreases as you sell more)

So: R(x) = (100 - 2x) × x = 100x - 2x²
```

### Solved Example

**Problem**: Find quantity that maximizes revenue if p = 100 - 2x

```
Step 1: Write revenue function
  R(x) = p × x = (100 - 2x) × x
  R(x) = 100x - 2x²

Step 2: Find derivative
  R'(x) = 100 - 4x

Step 3: Set derivative = 0
  100 - 4x = 0
  -4x = -100
  x = 25 units

Step 4: Find maximum revenue
  R(25) = 100(25) - 2(25)²
  R(25) = 2500 - 2(625)
  R(25) = 2500 - 1250
  R(25) = $1,250

Answer: Sell 25 units for maximum revenue of $1,250
```

---

## Practice Problems (Try Yourself)

### Basic Derivatives
1. f(x) = x⁶ → f'(x) = ?
2. f(x) = 3x⁴ → f'(x) = ?
3. f(x) = x² + 4x - 7 → f'(x) = ?

### Marginal Analysis
4. C(x) = 500 + 30x + 0.5x². Find C'(x) and C'(50).
5. R(x) = 80x - 0.4x². Find R'(x) and R'(100).

### Profit Maximization
6. P(x) = -3x² + 120x - 400. Find maximum profit.
7. P(x) = -0.5x² + 50x - 200. Find optimal quantity.

---

## Answer Key

1. 6x⁵
2. 12x³
3. 2x + 4
4. C'(x) = 30 + x; C'(50) = $80
5. R'(x) = 80 - 0.8x; R'(100) = $0
6. x = 20 units; Max profit = $800
7. x = 50 units; Max profit = $1,050

---

## Quick Reference Card

```
POWER RULE:        xⁿ → n·x^(n-1)

CONSTANTS:         c → 0 (disappears)
                   cx → c

COMMON PATTERNS:
  x² → 2x          x³ → 3x²
  x⁴ → 4x³         x⁵ → 5x⁴

TO FIND MAXIMUM:
  1. Find f'(x)
  2. Set f'(x) = 0
  3. Solve for x
  4. Plug x into f(x)

BUSINESS TERMS:
  C'(x) = Marginal Cost
  R'(x) = Marginal Revenue
  P'(x) = Marginal Profit
```
