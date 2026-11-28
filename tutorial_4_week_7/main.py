
# Import the food_order function
from food_order import food_order


def main():

    try:
        # Get price and quantity from the customer
        price = input("Price (RM): ")
        quantity = input("Quantity: ")

        # Calculate the total payment
        total = food_order(price, quantity)

        # Display the total payment
        print(f"Total Payment = RM {total:.2f}")

    except ValueError as error:
        print(error)


# Run the main program
if __name__ == "__main__":
    main()
