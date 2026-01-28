import random


def get_difficulty():
    """Sets the range based on user choice."""
    print("\nSelect Difficulty:")
    print("1. Easy (1-10)\n2. Medium (1-50)\n3. Hard (1-100)")

    while True:
        choice = input("Enter choice (1/2/3): ")
        if choice == '1': return 10
        if choice == '2': return 50
        if choice == '3': return 100
        print("Invalid choice. Please select 1, 2, or 3.")


def play_game():
    best_score = float('inf')  # Initialize best score as infinity

    while True:
        max_range = get_difficulty()
        secret_number = random.randint(1, max_range)
        attempts = 0
        guess = -1

        print(f"\n--- I'm thinking of a number between 1 and {max_range} ---")

        # Main Guessing Loop
        while guess != secret_number:
            try:
                guess = int(input("Enter your guess: "))
                attempts += 1

                if guess < secret_number:
                    print("Too low! Try again.")
                elif guess > secret_number:
                    print("Too high! Try again.")
                else:
                    print(f"🎉 Correct! It took you {attempts} attempts.")

                    # Update best score
                    if attempts < best_score:
                        best_score = attempts
                        print(f"🏆 NEW BEST SCORE: {best_score} attempts!")
                    else:
                        print(f"Current Best: {best_score} attempts.")

            except ValueError:
                print("⚠️ Please enter a valid whole number.")

        # Replay Option
        replay = input("\nDo you want to play again? (y/n): ").lower()
        if replay != 'y':
            print("Thanks for playing! Final Best Score:", best_score)
            break


if __name__ == "__main__":
    print("Welcome to the Python Guessing Game!")
    play_game()