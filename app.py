import random

print("Welcome to the Random Number Guessing Game!")
print("I will think of a number between 1 and 100, and you have to guess it.")

secret_number = random.randint(1, 100)
attempts = 0
guessed = False

while not guessed:
    guess = input("Enter Your Guess: ")

    # Check if the input is a number
    if not guess.isdigit():
        print("Please enter a valid number!")
        continue

    guess = int(guess)
    attempts += 1

    if guess < secret_number:
        print("Too low! Try again.")
    elif guess > secret_number:
        print("Too high! Try again.")
    else:
        guessed = True
        print(f"Congratulations! You've guessed the number {secret_number} in {attempts} attempts.")
