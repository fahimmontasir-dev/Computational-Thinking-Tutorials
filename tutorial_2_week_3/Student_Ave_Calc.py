
# Initialize the choice variable to allow the program to start
choice = "y"

# Repeat the program while the user chooses to continue
while choice.lower() == "y":

    # Get the three quiz marks from the user
    quiz_1 = float(input("Enter Quiz 1 mark: "))
    quiz_2 = float(input("Enter Quiz 2 mark: "))
    quiz_3 = float(input("Enter Quiz 3 mark: "))

    # Calculate the average of the three quiz marks
    average = (quiz_1 + quiz_2 + quiz_3) / 3

    # Display the average mark
    print("Average mark:", round(average, 2))

    # Check whether the student passes or fails
    if average >= 50:
        print("Result: Pass")
    else:
        print("Result: Fail")

    # Ask whether the user wants to enter another student's marks
    choice = input("Continue? Select Y/N: ")

# Display a message when the program ends
print("Program Ended")
