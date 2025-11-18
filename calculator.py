def calculator():
    print("===== SIMPLE CALCULATOR =====")
    
    # Get first number
    try:
        num1 = float(input("Enter first number: "))
    except ValueError:
        print("Error: Please enter a valid number!")
        return

    # Get second number
    try:
        num2 = float(input("Enter second number: "))
    except ValueError:
        print("Error: Please enter a valid number!")
        return

    # Choose operator
    print("Choose an operator:")
    print("1. + (Addition)")
    print("2. - (Subtraction)")
    print("3. * (Multiplication)")
    print("4. / (Division)")

    operator = input("Enter the operator (+, -, *, /): ")

    # Operation handling
    if operator == "+":
        result = num1 + num2
        print(f"Result = {result}")

    elif operator == "-":
        result = num1 - num2
        print(f"Result = {result}")

    elif operator == "*":
        result = num1 * num2
        print(f"Result = {result}")

    elif operator == "/":
        # Division by zero check
        if num2 == 0:
            print("Error: Cannot divide by zero!")
        else:
            result = num1 / num2
            print(f"Result = {result}")
    else:
        print("Error: Invalid operator selected!")


# Run the calculator
calculator()
