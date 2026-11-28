
# Function for calculating the total bill
def calculate_total(coffee, tea, sandwich):

    coffee_cost = coffee * 8.50
    tea_cost = tea * 6.00
    sandwich_cost = sandwich * 12.00

    total = coffee_cost + tea_cost + sandwich_cost

    return total


# Function for printing the receipt
def print_receipt(customer_name, coffee, tea, sandwich, total):

    print("\n===== RECEIPT =====")
    print("Customer:", customer_name)
    print("Coffee:", coffee)
    print("Tea:", tea)
    print("Sandwich:", sandwich)
    print("Total RM", f"{total:.2f}")
    print("-------------------")
