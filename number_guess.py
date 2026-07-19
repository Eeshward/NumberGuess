import random

def number_guessing_game():
    score = 0

    print("Welcome to the Number Guessing Game!")

    while True:
        lower_bound = 1
        upper_bound = 100
        target_number = random.randint(lower_bound, upper_bound)
        max_attempts = 10
        attempts = 0

        print(f"\nI've selected a number between {lower_bound} and {upper_bound}. Try to guess it!")

        while attempts < max_attempts:
            try:
                user_guess = int(input("Enter your guess: "))
                attempts += 1

                if user_guess < lower_bound or user_guess > upper_bound:
                    print(f"Please guess a number between {lower_bound} and {upper_bound}.")
                elif user_guess < target_number:
                    print("Try a higher number.")
                elif user_guess > target_number:
                    print("Try a lower number.")
                else:
                    print(f"Congratulations! You guessed the number in {attempts} attempts.")
                    score += max_attempts - attempts + 1
                    break

                if attempts == max_attempts:
                    print(f"Sorry, you've run out of attempts.")
                    print(f"The correct number was: {target_number}")

            except ValueError:
                print("Invalid input! Please enter a valid integer.")

        play_again = input("\nDo you want to play again? (yes/no): ").strip().lower()

        if play_again != "yes":
            print(f"\nThanks for playing!")
            print(f"Your total score is: {score}")
            break


# Start the game
if __name__ == "__main__":
    number_guessing_game()