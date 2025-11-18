# Stored / declared login credentials
correct_username = "hopewell"
correct_password = "2468"

# Maximum login attempts
max_attempts = 3
attempts = 0

while attempts < max_attempts:
    print("\n=== LOGIN SYSTEM ===")

    # Get user input
    username = input("Enter username: ")
    password = input("Enter password: ")

    # Check credentials
    if username == correct_username and password == correct_password:
        print("\nLogin Successful! Welcome", username)
        break
    else:
        attempts += 1
        print("Incorrect username or password!")
        print(f"Attempts remaining: {max_attempts - attempts}")

# If user reaches maximum attempts
if attempts == max_attempts:
    print("\n*** ACCOUNT LOCKED ***")
    print("Too many failed attempts. Try again later.")
