import random

def number_guessing_game():
    secret_number = random.randint(1, 20)
    attempts = 0  # to count number of guesses

    print("Welcome to the Number Guessing Game!")
    print("I'm thinking of a number between 1 and 20.")


    while True:
        try:
            guess = int(input("Enter your guess: "))
            attempts += 1

            if guess < 1 or guess > 20:
                print("Please guess a number between 1 and 20.")
            elif guess < secret_number:
                print("Too low! Try again.")
            elif guess > secret_number:
                print("Too high! Try again.")
            else:
                print(f" Congratulations! You guessed it in {attempts} attempts.")
                break
        except ValueError:
            print("Invalid input! Please enter a number.")


while True:
    number_guessing_game()
    play_again = input("Do you want to play again? (yes/no): ").lower()
    if play_again != "yes":
        print("Thanks for playing! Goodbye ")
        break

