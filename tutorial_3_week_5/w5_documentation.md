# Tutorial 3: Café Billing System

## 1. Problem Analysis

### 1.1 Define the Problem Statement

A small café needs a Python program to calculate customer bills automatically. The program should accept the customer's name and the quantities of coffee, tea, and sandwiches ordered. It then calculates the total bill and prints a receipt showing the customer's order and total amount.

### 1.2 What are the Inputs?

- Customer name
- Coffee quantity
- Tea quantity
- Sandwich quantity

### 1.3 What are the Outputs?

- Customer name
- Coffee quantity ordered
- Tea quantity ordered
- Sandwich quantity ordered
- Total bill in Malaysian Ringgit (RM)

### 1.4 What Would Be the Typical Process Flow?

1. Start the program.
2. Ask the customer to enter their name.
3. Ask for the quantity of coffee.
4. Ask for the quantity of tea.
5. Ask for the quantity of sandwiches.
6. Calculate the total cost using the item prices.
7. Generate and display the receipt.
8. End the program.

### 1.5 What Are the Constraints?

- Coffee costs RM8.50 per cup.
- Tea costs RM6.00 per cup.
- Sandwiches cost RM12.00 each.
- Quantities must be non-negative whole numbers.
- The total must be calculated accurately.
- The currency used is Malaysian Ringgit (RM).

## 2. Problem Decomposition

The problem can be divided into smaller tasks:

1. **Customer Information:** Get the customer's name.
2. **Order Input:** Ask for the quantities of coffee, tea, and sandwiches.
3. **Bill Calculation:** Calculate the total price of all items.
4. **Receipt Generation:** Display the customer's information, quantities, and total bill.
5. **Program Execution:** Use the main program to connect all functions and execute the tasks.

## 3. Pseudocode

```text
START

INPUT customer_name
INPUT coffee_quantity
INPUT tea_quantity
INPUT sandwich_quantity

CALL calculate_total(coffee_quantity, tea_quantity, sandwich_quantity)

CALCULATE:
    coffee_cost = coffee_quantity * 8.50
    tea_cost = tea_quantity * 6.00
    sandwich_cost = sandwich_quantity * 12.00
    total = coffee_cost + tea_cost + sandwich_cost

CALL print_receipt(customer_name, coffee_quantity,
                   tea_quantity, sandwich_quantity, total)

DISPLAY customer name
DISPLAY item quantities
DISPLAY total bill

STOP
```

## 4. Conclusion

The Café Billing System demonstrates how functions and modular programming can simplify a programming task. By separating the calculation and receipt functions into different modules, the program becomes easier to understand, maintain, and reuse.