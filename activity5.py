# Simple ATM Simulator
correct_pin = "2468"      # You can change this
balance = 1000.00         # Starting balance
attempts = 3

# PIN Verification
while attempts > 0:
    pin = input("Please enter your PIN: ")

    if pin == correct_pin:
        print("\nLogin successful!\n")

        while True:
            print("=========== ATM MENU ===========")
            print("1. Check Balance")
            print("2. Deposit Money")
            print("3. Withdraw Money")
            print("4. Exit")
            print("================================")4

            choice = input("Enter your option (1-4): ")

            # Check Balance
            if choice == "1":
                print(f"\nYour Current Balance is: R{balance:.2f}\n")

            # Deposit
            elif choice == "2":
                try:
                    deposit = float(input("Enter amount to deposit: R"))
                    if deposit > 0:
                        balance += deposit
                        print(f"Deposit Successful! New Balance: R{balance:.2f}\n")
                    else:
                        print("Invalid amount! Deposit must be greater than 0.\n")
                except ValueError:
                    print("Please enter a valid number!\n")

            # Withdraw
            elif choice == "3":
                try:
                    withdraw = float(input("Enter amount to withdraw: R"))
                    if withdraw <= 0:
                        print("Invalid amount! Must be greater than 0.\n")
                    elif withdraw > balance:
                        print("Insufficient funds!\n")
                    else:
                        balance -= withdraw
                        print(f"Withdrawal Successful! New Balance: R{balance:.2f}\n")
                except ValueError:
                    print("Please enter a valid number!\n")

            # Exit Program
            elif choice == "4":
                print("\nThank you for using our ATM. Goodbye!")
                exit()

            else:
                print("Invalid option, please choose 1 - 4.\n")

    else:
        attempts -= 1
        print(f"Incorrect PIN! Attempts Remaining: {attempts}\n")

if attempts == 0:
    print("Your card has been blocked! Contact customer support.")
