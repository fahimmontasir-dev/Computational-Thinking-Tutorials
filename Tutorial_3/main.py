
# Import functions from utils.py
from utils import calculate_total, print_receipt

# Get customer information
customer_name = input("Customer name: ")

# Get item quantities
coffee = int(input("Coffee quantity: "))
tea = int(input("Tea quantity: "))
sandwich = int(input("Sandwich quantity: "))

# Calculate the total bill
total = calculate_total(coffee, tea, sandwich)

# Print the customer receipt
print_receipt(customer_name, coffee, tea, sandwich, total)
