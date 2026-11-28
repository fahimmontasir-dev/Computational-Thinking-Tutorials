
# Function to calculate the total food order
def food_order(price, quantity):

    # Validate the price
    try:
        price = float(price)
    except (ValueError, TypeError):
        raise ValueError("Invalid price")

    if price <= 0:
        raise ValueError("Invalid price")

    # Validate the quantity
    try:
        quantity = int(quantity)
    except (ValueError, TypeError):
        raise ValueError("Invalid quantity")

    if quantity <= 0:
        raise ValueError("Invalid quantity")

    # Calculate the total payment
    total = price * quantity

    return round(total, 2)
