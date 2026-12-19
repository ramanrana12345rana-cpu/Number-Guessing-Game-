
import random

number = random.randint(1, 100)
attempts = 0

print("Welcome to Number Guessing Game!")

while True:
    guess = int(input("Guess a number (1-100): "))
    attempts += 1

    if guess == number:
        print("Congratulations! You guessed it!")
        print("Attempts:", attempts)
        break

    elif guess < number:
        print("Too low! Try again.")

    else:
        print("Too high! Try again.")
