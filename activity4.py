import random
print("Welcome to the Number Guessing Game!")
print("I am thinking of a number between 0 and 10.")

# Generate a random number between 0 and 10
number_to_guess = random.randint(0, 10)

# Initialize attempts
attempts = 0

while True:
    try:
        guess = int(input("Enter your guess: "))
        attempts += 1

        if guess < number_to_guess:
            print("Your guess is too low.")
        elif guess > number_to_guess:
            print("Your guess is too big.")
        else:
            print(f"Congratulations! You guessed the number {number_to_guess} in {attempts} attempts!")
            break  # Exit the loop when guessed correctly

    except ValueError:
        print("Please enter a valid integer between 0 and 10.")
