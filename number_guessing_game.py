import random

# Number Guessing Game

def play_guessing_game():
    """Main guessing game loop."""
    print("=" * 35)
    print("      Number Guessing Game")
    print("=" * 35)

    while True:
        # Generate random number between 1 and 100
        secret_number = random.randint(1, 100)
        attempts = 0

        print("\nI have picked a number between 1 and 100.")
        print("Try to guess it!\n")

        while True:
            try:
                guess = int(input("Guess a number between 1 and 100: "))
            except ValueError:
                print("Please enter a valid number!")
                continue

            attempts += 1

            # Check the guess
            if guess < secret_number:
                print("Too low!")
            elif guess > secret_number:
                print("Too high!")
            else:
                print(f"Correct! You guessed the number in {attempts} attempt(s).")
                break

            print("Guess again: ", end="")

        # Ask to play again
        play_again = input("\nPlay again? (yes/no): ").lower().strip()
        if play_again != "yes":
            print("\nThanks for playing! Goodbye!")
            break

# Run the game
play_guessing_game()
