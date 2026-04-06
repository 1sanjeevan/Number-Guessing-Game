import random

print("=== Number Guessing Game ===")
print("Guess a number between 1 and 100!")

secret_number = random.randint(1, 100)
attempts = 0

while True:
    try:
        guess = int(input("\nEnter your guess: "))
        attempts += 1

        if guess < secret_number:
            print("Too low! Try higher.")
        elif guess > secret_number:
            print("Too high! Try lower.")
        else:
            print(f" Correct! You guessed it in {attempts} attempts!")
            break

    except ValueError:
        print("Invalid input! Please enter a whole number.")

play_again = input("\nPlay again? (yes/no): ").lower()
if play_again == 'yes':
    exec(open(__file__).read())
else:
    print("Thanks for playing!")