try:
    number = int(input("Enter an integer: "))   # Take user input and convert to integer
    
    if number % 2 == 0:                         # Check if even
        print(f"{number} is an EVEN number.")
    else:
        print(f"{number} is an ODD number.")

except ValueError:
    print("❌ Error: Please enter a valid integer number.")
