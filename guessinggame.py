import random

def guessing_game():
    print("🎯 Welcome to the Number Guessing Game!")
    print("I have selected a number between 1 and 100.")
    print("Try to guess it!\n")

    number = random.randint(1, 100)
    attempts = 0

    while True:
        try:
            guess = int(input("Enter your guess: "))
            attempts += 1

            if guess < number:
                print("Too low! Try again.\n")

            elif guess > number:
                print("Too high! Try again.\n")

            else:
                print(f"\n🎉 Congratulations! You guessed the number {number} correctly.")
                print(f"It took you {attempts} attempts to win.")
                break

        except ValueError:
            print("Invalid input! Please enter a valid number.\n")


if __name__ == "__main__":
    guessing_game()