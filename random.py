import random

print("Welcome to the Number Guessing Game!")
print("I'm thinking of a number between 1 and 10.")
secret_number = random.randint(1, 10)
guess = int(input("please guess a number from 1 to 10"))
match guess:
    case _ if guess < secret_number:
        print("Too low!")
    case _ if guess > secret_number:
        print("Too high!")
    case _:
        print("Congratulations! You've guessed the number!")